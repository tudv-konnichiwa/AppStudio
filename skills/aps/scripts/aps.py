#!/usr/bin/env python3
"""Project state and dependency management for the AppStudio skill."""

import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from urllib.parse import urlparse

PLUGIN = Path(__file__).resolve().parents[3]
REFERENCES = Path(__file__).resolve().parents[1] / "references"
PHASES = ("Discovery & Strategy", "Design", "Coding", "QA & Release", "Growth")
PLATFORMS = ("ios", "android")
HOSTS = {"codex": "codex", "claude": "claude-code", "agy": "antigravity"}
PHASE_SKILLS = {
    1: ("appstudio-discovery", "appstudio-strategy"),
    2: ("wireframe-first", "ui-ux-pro-max", "design-taste-frontend"),
    3: (),
    4: ("appstudio-qa", "appstudio-launch", "appstudio-release", "app-launch", "metadata-optimization"),
    5: ("growth-experiments",),
}
PHASE_EXTRAS = {
    1: {"competitor-analysis", "mobile-business-model"},
    2: set(),
    3: {"native-screen-implementation", "swiftui-expert-skill", "edge-to-edge", "adaptive"},
    4: {"play-policy-insights"},
    5: set(),
}
RELEASE_SKILLS = {
    "qa": ("appstudio-qa",),
    "listing": ("appstudio-launch", "app-launch", "metadata-optimization"),
    "release": ("appstudio-release",),
}
BRIEF_SECTIONS = {
    "idea": ("idea", "ý tưởng"),
    "research": ("research", "nghiên cứu"),
    "validation": ("validation", "kiểm chứng", "xác thực"),
    "counterargument": ("counterargument", "phản biện"),
    "strategy": ("strategy", "chiến lược"),
}
BRIEF_HEADING = re.compile(r"^ {0,3}##[ \t]+(.+?)[ \t]*#*[ \t]*$", re.MULTILINE)


def atomic_write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as temp:
        name = temp.name
        try:
            temp.write(content)
        except Exception:
            os.unlink(name)
            raise
    try:
        os.replace(name, path)
    finally:
        if os.path.exists(name):
            os.unlink(name)


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def project_root(args):
    return Path(args.workspace).expanduser().resolve() / ".appstudio" / "projects"


def setup_agents(workspace, host):
    if host != "codex":
        return []
    outputs = {}
    for source in sorted((PLUGIN / "agents").glob("*.md")):
        _, header, body = source.read_text(encoding="utf-8").split("---", 2)
        fields = dict(line.strip().split(": ", 1) for line in header.splitlines() if line.strip())
        values = {"name": fields["name"], "description": fields["description"], "developer_instructions": body.strip()}
        target = workspace / ".codex" / "agents" / (source.stem + ".toml")
        outputs[target] = "".join(f"{key} = {json.dumps(value, ensure_ascii=False)}\n" for key, value in values.items())
    conflicts = [str(path) for path, content in outputs.items() if path.exists() and path.read_text(encoding="utf-8") != content]
    if conflicts:
        raise ValueError("Existing Codex role files differ from the bundled version: " + ", ".join(conflicts))
    for path, content in outputs.items():
        if not path.exists():
            atomic_write(path, content)
    return sorted(path.stem for path in outputs)


def slug(text):
    ascii_text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", ascii_text.lower()).strip("-")[:48].rstrip("-") or "app"


def save(path, project):
    atomic_write(path, json.dumps(project, ensure_ascii=False, indent=2) + "\n")


def init(args):
    workspace = Path(args.workspace).expanduser().resolve()
    roles = setup_agents(workspace, args.host)
    fields = (args.idea, args.language, args.mode, args.scope)
    if not any(fields):
        return {"status": "awaiting_input", "fields": ["idea", "language", "mode", "scope"], "roles": roles}
    if not all(value and value.strip() for value in fields):
        raise ValueError("Provide an idea, language, planning mode, and scope before creating a project.")
    title = args.title or args.idea.splitlines()[0][:72].strip()
    base = slug(title)
    for suffix in range(1, 10000):
        identifier = base if suffix == 1 else f"{base}-{suffix}"
        folder = project_root(args) / identifier
        try:
            folder.mkdir(parents=True)
            break
        except FileExistsError:
            continue
    else:
        raise ValueError("No project identifier is available for this title.")
    project = {
        "schema": 1, "id": identifier, "title": title, "idea": args.idea, "language": args.language,
        "mode": args.mode, "scope": args.scope, "host": args.host, "platforms": sorted(set(args.platform)),
        "phases": {str(number): {"state": "pending", "revision": 0} for number in range(1, 6)},
        "design": {"mode": None, "wireframe": None, "figma": {}, "approved": {}},
        "coding": {}, "qa": {}, "listing": None, "release": {}, "blockers": {},
    }
    save(folder / "project.json", project)
    return {"status": "created", "project": project, "directory": str(folder), "roles": roles}


def get_project(args):
    root = project_root(args)
    identifier = args.project
    if identifier:
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", identifier):
            raise ValueError("Invalid project identifier.")
        path = root / identifier / "project.json"
    else:
        candidates = sorted(root.glob("*/project.json"))
        if len(candidates) != 1:
            raise ValueError("Select a project with --project. Available projects: " + ", ".join(p.parent.name for p in candidates))
        path = candidates[0]
    return path, read_json(path)


def entry(project, phase):
    return project["phases"][str(phase)]


def complete(project, phase, artifact):
    previous = entry(project, phase)
    project["phases"][str(phase)] = {
        "state": "complete", "revision": previous["revision"] + 1,
        "artifact": artifact, "previous": previous.get("artifact"),
    }


def pending(project, phase, state="stale"):
    current = entry(project, phase)
    if current["state"] == "complete" or state != "stale":
        current["state"] = state


def affected_platforms(project, platform):
    if platform:
        if project["platforms"] and platform not in project["platforms"]:
            raise ValueError(f"{platform} is outside the approved project scope.")
        return [platform]
    return project["platforms"]


def invalidate_platforms(project, platforms):
    for platform in platforms:
        coding = project["coding"].get(platform)
        if coding and coding.get("delivery"):
            coding["stale"] = True
        qa = project["qa"].get(platform)
        if qa:
            qa["stale"] = True
        release = project["release"].get(platform)
        if release:
            release["stale"] = True
    for phase in (3, 4, 5):
        pending(project, phase)


def coding_ready(project):
    platforms = project["platforms"]
    return bool(platforms) and all(project["coding"].get(p, {}).get("delivery") and not project["coding"][p].get("stale") for p in platforms)


def release_ready(project):
    platforms = project["platforms"]
    return bool(platforms) and all(project["release"].get(p, {}).get("published") and not project["release"][p].get("stale") for p in platforms)


def release_readiness(project, role, platform, build):
    if role == "listing":
        if entry(project, 1)["state"] != "complete":
            return {"state": "waiting", "reason": "An approved brief is required for the listing."}
        return {"state": "ready"}
    if role == "qa":
        if build and not platform:
            return {"state": "waiting", "reason": "Select a platform for the supplied build."}
        targets = affected_platforms(project, platform)
        for target in targets:
            coding = project["coding"].get(target, {})
            current = coding.get("build")
            if not coding.get("stale") and ((not build and current) or (build and current in (None, build))):
                return {"state": "ready"}
        return {"state": "waiting", "reason": "QA requires a current build for the selected platform."}
    targets = affected_platforms(project, platform)
    if project["listing"] and any(
        (qa := project["qa"].get(target, {})).get("build") and not qa.get("stale")
        and (not build or qa["build"] == build)
        for target in targets
    ):
        return {"state": "ready"}
    return {"state": "waiting", "reason": "Release requires a listing and current QA for the candidate build."}


def readiness(project, phase, platform=None, role=None, build=None):
    current = entry(project, phase)
    if phase == 3:
        targets = affected_platforms(project, platform)
        pending_figma = sorted(set(targets) & set(project["design"].get("pending_figma", [])))
        if pending_figma:
            return {"state": "waiting", "reason": "Approve the updated Figma mapping for: " + ", ".join(pending_figma)}
    if phase == 4 and role:
        return release_readiness(project, role, platform, build)
    if current["state"] == "complete" and project.get("draft", {}).get("phase") != phase:
        return {"state": "complete"}
    if phase == 2:
        if entry(project, 1)["state"] != "complete":
            return {"state": "waiting", "reason": "An approved brief is required."}
        if project["design"]["mode"] == "figma" and current["state"] == "waiting":
            return {"state": "waiting", "reason": "An approved Figma design and frame mapping are required."}
    if phase == 3:
        if entry(project, 1)["state"] != "complete":
            return {"state": "waiting", "reason": "An approved brief is required."}
        if not targets:
            return {"state": "waiting", "reason": "Select the target platforms."}
        missing = [p for p in targets if not project["design"]["approved"].get(p)]
        if missing:
            return {"state": "waiting", "reason": "Approved design missing for: " + ", ".join(missing)}
    if phase == 4 and not any(item.get("delivery") and not item.get("stale") for item in project["coding"].values()):
        return {"state": "ready", "reason": "Listing preparation can proceed. QA needs a build."}
    if phase == 5 and not release_ready(project):
        return {"state": "waiting", "reason": "A recorded release is required."}
    return {"state": "ready"}


def dependency_contexts(project, phase, field, role=None, repo=None, host=None):
    return {
        target: value for target, value in project.get(field, {}).items()
        if target.startswith(f"{phase}:")
        and (not role or target.split(":", 3)[1] in (role, "all"))
        and (not host or target.split(":", 3)[2] == host)
        and (not repo or target.split(":", 3)[-1] == repo)
    }


def phase_context(args, project, phase):
    role = getattr(args, "role", None)
    if phase == 4 and args.command == "record":
        kind = getattr(args, "kind", None)
        role = "release" if kind == "published" else kind
    platform = getattr(args, "platform", None)
    coding = project["coding"].get(platform, {}) if phase == 3 else {}
    host = coding.get("integration") or getattr(args, "host", None)
    if not host:
        host = project.get("preflight_hosts", {}).get(str(phase)) or project.get("host")
    return role, coding.get("repo"), host


def dependency_gate(args, project, phase, check):
    role, repo, host = phase_context(args, project, phase)
    blockers = dependency_contexts(project, phase, "blockers", role, repo, host)
    if check["state"] != "complete":
        if blockers:
            check = {"state": "blocked", "reason": "Resolve the required dependencies or record the user's explicit waiver."}
        elif check["state"] == "ready" and not dependency_contexts(project, phase, "preflights", role, repo, host):
            check = {"state": "preflight_required", "reason": "Run the dependency check before starting phase work."}
    return {**check, "dependency_blockers": blockers}


def waive_dependency(args, project):
    if not args.reason.strip():
        raise ValueError("Record why the user explicitly approved this waiver.")
    if args.name == "specify":
        raise ValueError("Spec Kit is required for Coding and cannot be waived.")
    active = dependency_contexts(project, args.phase, "blockers")
    matching = [target for target, failures in active.items() if args.name in failures]
    if not matching:
        raise ValueError("Only a dependency currently blocking this phase can be waived.")
    project.setdefault("dependency_waivers", {}).setdefault(str(args.phase), {})[args.name] = args.reason.strip()
    for target in matching:
        failures = project["blockers"][target]
        failures.pop(args.name)
        if not failures:
            project["blockers"].pop(target)


def choose_design(args, project):
    if entry(project, 1)["state"] != "complete":
        raise ValueError("Approve the brief before choosing a design route.")
    design = project["design"]
    design["wireframe"] = args.wireframe
    design["mode"] = args.route
    design["handoff"] = args.handoff
    if args.route == "figma" and not args.handoff:
        raise ValueError("A Figma design handoff artifact is required.")
    design["pending_figma"] = project["platforms"][:] if args.route == "figma" else []
    pending(project, 2, "waiting" if args.route == "figma" else "in_progress")


def figma_link(link):
    parsed = urlparse(link)
    if parsed.scheme != "https" or parsed.netloc not in {"figma.com", "www.figma.com"} or not parsed.path.strip("/"):
        raise ValueError("Provide a Figma HTTPS design or frame URL.")


def import_figma(args, project):
    if project["design"]["mode"] != "figma":
        raise ValueError("Choose the Figma design route first.")
    figma_link(args.url)
    targets = affected_platforms(project, args.platform)
    if not targets:
        targets = ["all"]
    for target in targets:
        project["design"]["figma"][target] = args.url
    pending_targets = set(project["design"].get("pending_figma", []))
    project["design"]["pending_figma"] = sorted(pending_targets | set(targets))
    pending(project, 2, "waiting")


def record_design(args, project):
    mode = project["design"]["mode"]
    if not mode:
        raise ValueError("Choose a design route before recording a design.")
    targets = affected_platforms(project, args.platform)
    if not targets:
        raise ValueError("Select the target platforms in the approved brief first.")
    for platform in targets:
        if mode == "figma" and not (project["design"]["figma"].get(platform) or project["design"]["figma"].get("all")):
            raise ValueError(f"Import a Figma URL for {platform} before approving the design.")
    for platform in targets:
        project["design"]["approved"][platform] = {
            "artifact": args.artifact,
            "figma": (project["design"]["figma"].get(platform) or project["design"]["figma"].get("all")) if mode == "figma" else None,
        }
    pending_targets = set(project["design"].get("pending_figma", []))
    project["design"]["pending_figma"] = sorted(pending_targets - set(targets) - {"all"})
    invalidate_platforms(project, targets)
    if not project["design"]["pending_figma"] and all(project["design"]["approved"].get(p) for p in project["platforms"]):
        complete(project, 2, args.artifact)


def configure_code(args, project):
    affected_platforms(project, args.platform)
    if not project["platforms"]:
        raise ValueError("Approve a brief with target platforms first.")
    repo = Path(args.repo).expanduser().resolve()
    if not repo.is_dir():
        raise ValueError("The target code repository must already exist.")
    feature = Path(args.feature)
    if feature.is_absolute() or ".." in feature.parts or len(feature.parts) < 2 or feature.parts[0] != "specs":
        raise ValueError("Use a repository-relative feature directory under specs/.")
    coding = project["coding"].setdefault(args.platform, {})
    if coding.get("integration") and (coding["repo"], coding["integration"]) != (str(repo), args.integration):
        raise ValueError("This platform already has a pinned repository and integration. Resolve the migration explicitly.")
    previous = coding.get("feature")
    if previous and previous != feature.as_posix():
        coding["previous_feature"] = previous
        invalidate_platforms(project, [args.platform])
    coding.update(repo=str(repo), integration=args.integration, feature=feature.as_posix())


def validate_brief(artifact, directory, workspace):
    path = Path(artifact).expanduser()
    paths = (path,) if path.is_absolute() else (directory / path, workspace / path)
    brief = next((item for item in paths if item.is_file()), None)
    if not brief or brief.suffix.casefold() != ".md":
        raise ValueError("An existing Markdown brief is required for Phase 1 approval.")
    text = unicodedata.normalize("NFC", brief.read_text(encoding="utf-8"))
    text = re.sub(r"^ {0,3}(`{3,}|~{3,})[^\n]*\n.*?^ {0,3}\1[ \t]*$", "", text, flags=re.MULTILINE | re.DOTALL)
    headings = list(BRIEF_HEADING.finditer(text))
    present = set()
    for index, heading in enumerate(headings):
        raw = heading.group(1)
        key = re.search(r"<!--\s*aps:([a-z]+)\s*-->", raw)
        label = re.sub(r"<!--.*?-->", "", raw).strip().casefold()
        section = key.group(1) if key else next(
            (name for name, labels in BRIEF_SECTIONS.items() if label in labels), None
        )
        end = headings[index + 1].start() if index + 1 < len(headings) else len(text)
        body = re.sub(r"<!--.*?-->", "", text[heading.end():end], flags=re.DOTALL)
        if section in BRIEF_SECTIONS and any(char.isalnum() for char in body):
            present.add(section)
    missing = [name.title() for name in BRIEF_SECTIONS if name not in present]
    if missing:
        raise ValueError("The brief is missing section content: " + ", ".join(missing))


def record(args, project):
    phase = args.phase
    if phase in (1, 2) and not args.approved:
        raise ValueError("Explicit user approval is required.")
    if phase == 1:
        new_platforms = sorted(set(args.platforms or project["platforms"]))
        affected = sorted(set(project["platforms"]) | set(new_platforms))
        if args.platform:
            if new_platforms != project["platforms"]:
                raise ValueError("A platform-specific brief edit cannot change the target platform list.")
            affected = affected_platforms(project, args.platform)
        project["platforms"] = new_platforms
        if entry(project, 1)["revision"]:
            for platform in affected:
                project["design"]["approved"].pop(platform, None)
            pending(project, 2)
            invalidate_platforms(project, affected)
        complete(project, phase, args.artifact)
    elif phase == 2:
        record_design(args, project)
    elif phase == 3:
        if not args.platform or not args.build:
            raise ValueError("A platform and build identifier are required.")
        check = readiness(project, phase, args.platform)
        if check["state"] == "waiting":
            raise ValueError(check["reason"])
        coding = project["coding"].get(args.platform)
        if not coding or not coding.get("feature"):
            raise ValueError("Record the platform repository, Spec Kit integration, and feature directory first.")
        coding.update(delivery=args.artifact, build=args.build, stale=False)
        for mapping in ("qa", "release"):
            if args.platform in project[mapping]:
                project[mapping][args.platform]["stale"] = True
        for downstream in (4, 5):
            pending(project, downstream)
        if coding_ready(project):
            complete(project, phase, args.artifact)
    elif phase == 4:
        if args.kind == "listing":
            project["listing"] = args.artifact
            for release in project["release"].values():
                release["stale"] = True
            pending(project, 4)
            pending(project, 5)
            return
        if not args.kind or not args.platform or not args.build:
            raise ValueError("Select a release record kind, platform, and build.")
        affected_platforms(project, args.platform)
        platform = args.platform
        coding = project["coding"].get(platform, {})
        if args.kind == "qa":
            if coding.get("build") and (coding["build"] != args.build or coding.get("stale")):
                raise ValueError("QA must reference the current build for this platform.")
            project["qa"][platform] = {"artifact": args.artifact, "build": args.build, "stale": False}
            if platform in project["release"]:
                project["release"][platform]["stale"] = True
            pending(project, 4)
            pending(project, 5)
            return
        qa = project["qa"].get(platform, {})
        if not args.approved or not project["listing"] or qa.get("build") != args.build or qa.get("stale"):
            raise ValueError("Release requires user approval, a listing, and current QA for the exact build.")
        if args.kind == "published":
            decision = project["release"].get(platform, {})
            if decision.get("build") != args.build or decision.get("stale"):
                raise ValueError("Record approval of this exact release candidate first.")
            decision.update(published=args.artifact)
            if release_ready(project):
                complete(project, phase, args.artifact)
        else:
            project["release"][platform] = {"artifact": args.artifact, "build": args.build, "stale": False}
    elif phase == 5:
        if not release_ready(project):
            raise ValueError("Record the released version before recording growth results.")
        complete(project, phase, args.artifact)


def skill_locations(name, workspaces=()):
    home = Path.home()
    roots = [PLUGIN / "skills", home / ".agents/skills", home / ".claude/skills", home / ".gemini/config/skills"]
    for workspace in workspaces:
        roots.extend([workspace / ".agents/skills", workspace / ".claude/skills"])
    roots.extend(home.glob(".codex/plugins/cache/android-skills/android-skills/*"))
    for root in roots:
        direct = root / name / "SKILL.md"
        resources = {
            "design-taste-frontend": ("scripts/gate.mjs", "references/layout-v4.md"),
            "ui-ux-pro-max": ("scripts/search.py",),
        }.get(name, ())
        if direct.is_file() and os.access(direct, os.R_OK) and all(
            (direct.parent / resource).is_file() for resource in resources
        ):
            return direct
        if root.parent.name == "android-skills" and root.is_dir():
            for match in root.glob(f"**/{name}/SKILL.md"):
                if os.access(match, os.R_OK):
                    return match
    return None


def execute(command, directory):
    try:
        result = subprocess.run(command, cwd=directory, capture_output=True, text=True, timeout=300, check=False)
    except (OSError, subprocess.TimeoutExpired) as error:
        return str(error)
    if result.returncode:
        return (result.stderr or result.stdout or f"Exited with {result.returncode}").strip()[-650:]
    return None


def dependency_source(item):
    repo = item["source"]
    if not item.get("ref"):
        return repo
    suffix = "/" + item["path"] if item.get("path") else ""
    return f"https://github.com/{repo}/tree/{item['ref']}{suffix}"


def dependencies(args, project):
    workspace = Path(args.workspace).expanduser().resolve()
    repo = Path(args.repo).expanduser().resolve() if args.repo else workspace
    if not repo.is_dir():
        raise ValueError("The dependency destination must be an existing directory.")
    registry = read_json(REFERENCES / "dependencies.json")
    unexpected = set(args.skill) - PHASE_EXTRAS[args.phase]
    if unexpected:
        raise ValueError("Unsupported optional phase skill: " + ", ".join(sorted(unexpected)))
    applicable = {}
    failures = {}
    waivers = project.get("dependency_waivers", {}).get(str(args.phase), {})
    waived = {}
    baseline = RELEASE_SKILLS[args.role] if args.phase == 4 and args.role else PHASE_SKILLS[args.phase]
    for name in dict.fromkeys((*baseline, *args.skill)):
        location = skill_locations(name, (repo, workspace))
        if not location and args.install and name in registry and name not in waivers:
            source = dependency_source(registry[name])
            error = execute(["npx", "skills", "add", source, "--skill", name, "-a", HOSTS[args.host], "-y"], repo)
            if error:
                failures[name] = error
            location = skill_locations(name, (repo, workspace))
        if location:
            applicable[name] = str(location)
        else:
            failures.setdefault(name, "Required skill is missing or unreadable.")
    tools = {1: ["agent-reach"], 3: ["specify"], 5: ["agent-reach"]}.get(args.phase, [])
    if args.phase == 4 and args.research:
        tools.append("agent-reach")
    if args.phase == 4 and args.maestro:
        tools.append("maestro")
    for name in tools:
        location = shutil.which(name)
        if name == "agent-reach" and not location and args.install and args.setup_agent_reach and name not in waivers:
            error = execute(["uv", "tool", "install", "https://github.com/Panniantong/Agent-Reach/releases/download/v1.6.2/agent-reach.zip"], workspace)
            if error:
                failures[name] = error
            location = shutil.which(name) or (
                str(Path.home() / ".local/bin/agent-reach") if (Path.home() / ".local/bin/agent-reach").is_file() else None
            )
        if location and name == "agent-reach" and name not in failures:
            if args.install and args.setup_agent_reach and name not in waivers and not (Path.home() / ".agent-reach" / "config.yaml").exists():
                error = execute([location, "setup"], workspace)
                if error:
                    failures[name] = error
            if name not in failures:
                error = execute([location, "channels"], workspace)
                if error:
                    failures[name] = error
        if location and name not in failures:
            applicable[name] = location
        elif name not in failures:
            failures[name] = "Tool unavailable. Use the documented installation procedure and recheck."
    target = f"{args.phase}:{args.role or 'all'}:{args.host}:{repo}"
    project.setdefault("preflight_hosts", {})[str(args.phase)] = args.host
    for name in failures.keys() & waivers.keys():
        waived[name] = {"reason": waivers[name], "failure": failures.pop(name)}
    project.setdefault("preflights", {})
    if failures:
        project["preflights"].pop(target, None)
        project["blockers"][target] = failures
    else:
        project["blockers"].pop(target, None)
        project["preflights"][target] = True
    return {"phase": args.phase, "ready": not failures, "resolved": applicable, "blockers": failures, "waived": waived}


def command(args):
    if args.command == "init":
        return init(args)
    path, project = get_project(args)
    action = args.command
    if action == "status":
        checks = {i: dependency_gate(args, project, i, readiness(project, i)) for i in range(1, 6)}
        return {"directory": str(path.parent), "project": project, "readiness": checks}
    if action in {"run", "next"}:
        phase = args.phase if action == "run" else project.get("draft", {}).get("phase")
        if action == "next" and not phase:
            phase = next((i for i in range(1, 6) if entry(project, i)["state"] != "complete"), 0)
        if not phase:
            return {"state": "complete", "directory": str(path.parent), "project": project}
        check = dependency_gate(args, project, phase, readiness(project, phase, args.platform, args.role, args.build))
        return {
            "phase": phase, **check, "directory": str(path.parent), "project": project,
        }
    if action == "design":
        choose_design(args, project)
    elif action == "figma":
        import_figma(args, project)
    elif action == "configure-code":
        configure_code(args, project)
    elif action == "record":
        role, repo, host = phase_context(args, project, args.phase)
        blockers = dependency_contexts(project, args.phase, "blockers", role, repo, host)
        if blockers:
            names = sorted({name for failures in blockers.values() for name in failures})
            raise ValueError("Required dependencies are blocked: " + ", ".join(names))
        waivers = project.get("dependency_waivers", {}).get(str(args.phase), {})
        if (args.phase == 1 or waivers) and not dependency_contexts(project, args.phase, "preflights", role, repo, host):
            raise ValueError("Recheck phase dependencies before recording the artifact or approval.")
        if args.phase == 1:
            validate_brief(args.artifact, path.parent, Path(args.workspace).expanduser().resolve())
        record(args, project)
        if project.get("draft", {}).get("phase") == args.phase:
            project.pop("draft")
    elif action == "update":
        project["draft"] = {"phase": args.phase, "change": args.change}
    elif action == "waive-dependency":
        waive_dependency(args, project)
    elif action == "choices":
        for key in ("mode", "scope"):
            value = getattr(args, key)
            if value:
                project[key] = value
    elif action == "deps":
        result = dependencies(args, project)
        save(path, project)
        return result
    save(path, project)
    return {"directory": str(path.parent), "project": project}


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workspace", default=".")
    parser.add_argument("--project")
    sub = parser.add_subparsers(dest="command", required=True)
    init_parser = sub.add_parser("init")
    for field in ("idea", "title", "language"):
        init_parser.add_argument(f"--{field}")
    init_parser.add_argument("--mode", choices=("brief", "standard"))
    init_parser.add_argument("--scope", choices=("mvp", "full"))
    init_parser.add_argument("--host", choices=HOSTS, default="codex")
    init_parser.add_argument("--platform", action="append", choices=PLATFORMS, default=[])
    sub.add_parser("status").add_argument("--host", choices=HOSTS)
    next_parser = sub.add_parser("next")
    next_parser.add_argument("--role", choices=RELEASE_SKILLS)
    next_parser.add_argument("--platform", choices=PLATFORMS)
    next_parser.add_argument("--build")
    next_parser.add_argument("--host", choices=HOSTS)
    for action in ("run", "update", "record", "deps"):
        item = sub.add_parser(action)
        item.add_argument("phase", type=int, choices=range(1, 6))
        if action == "run":
            item.add_argument("--platform", choices=PLATFORMS)
            item.add_argument("--role", choices=RELEASE_SKILLS)
            item.add_argument("--build")
            item.add_argument("--host", choices=HOSTS)
        elif action == "update":
            item.add_argument("change", nargs="?", default="")
        elif action == "record":
            item.add_argument("--artifact", required=True)
            item.add_argument("--approved", action="store_true")
            item.add_argument("--platform", choices=PLATFORMS)
            item.add_argument("--platforms", nargs="+", choices=PLATFORMS)
            item.add_argument("--build")
            item.add_argument("--host", choices=HOSTS)
            item.add_argument("--kind", choices=("qa", "listing", "release", "published"))
        else:
            item.add_argument("--host", required=True, choices=HOSTS)
            item.add_argument("--repo")
            item.add_argument("--role", choices=RELEASE_SKILLS)
            item.add_argument("--skill", action="append", default=[])
            for flag in ("install", "setup-agent-reach", "maestro", "research"):
                item.add_argument(f"--{flag}", action="store_true")
    waiver = sub.add_parser("waive-dependency")
    waiver.add_argument("phase", type=int, choices=range(1, 6))
    waiver.add_argument("name")
    waiver.add_argument("--reason", required=True)
    design = sub.add_parser("design")
    design.add_argument("route", choices=("studio", "figma"))
    design.add_argument("--wireframe", required=True)
    design.add_argument("--handoff")
    figma = sub.add_parser("figma")
    figma.add_argument("url")
    figma.add_argument("--platform", choices=PLATFORMS)
    coding = sub.add_parser("configure-code")
    coding.add_argument("--platform", required=True, choices=PLATFORMS)
    coding.add_argument("--repo", required=True)
    coding.add_argument("--integration", required=True, choices=HOSTS)
    coding.add_argument("--feature", required=True)
    choices = sub.add_parser("choices")
    choices.add_argument("--mode", choices=("brief", "standard"))
    choices.add_argument("--scope", choices=("mvp", "full"))
    return parser.parse_args()


def main():
    try:
        output = command(parse_args())
    except (OSError, ValueError, KeyError) as error:
        print(json.dumps({"error": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 1
    print(json.dumps(output, ensure_ascii=False, indent=2))
    return 1 if output.get("ready") is False else 0


if __name__ == "__main__":
    sys.exit(main())
