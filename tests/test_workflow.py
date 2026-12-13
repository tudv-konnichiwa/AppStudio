"""End-to-end tests for portable state and approval gates."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/aps/scripts/aps.py"


class WorkflowTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.workspace = Path(self.temp.name)
        self.ios = self.workspace / "ios"
        self.android = self.workspace / "android"
        self.ios.mkdir()
        self.android.mkdir()

    def call(self, *args, ok=True, env=None):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "--workspace", str(self.workspace), *map(str, args)],
            text=True, capture_output=True, env=env, check=False,
        )
        if ok:
            self.assertEqual(result.returncode, 0, result.stderr or result.stdout)
        else:
            self.assertNotEqual(result.returncode, 0, result.stdout)
        return json.loads(result.stdout or result.stderr)

    def init(self, mode="brief", scope="full"):
        return self.call("init", "--host", "codex", "--idea", "Ứng dụng đọc tài liệu", "--title", "Focus Reader",
                         "--language", "Vietnamese", "--mode", mode, "--scope", scope)

    def approve_brief(self):
        self.call("record", 1, "--artifact", "brief-v1.md", "--approved", "--platforms", "ios", "android")

    def attach_and_approve_figma(self):
        self.call("design", "figma", "--wireframe", "wireframe.md", "--handoff", "design-handoff.md")
        self.assertEqual(self.call("next")["state"], "waiting")
        self.assertEqual(self.call("run", 3)["state"], "waiting")
        self.call("figma", "https://www.figma.com/design/file/Focus-Reader?node-id=1-1")
        self.assertEqual(self.call("next")["state"], "waiting")
        self.call("record", 2, "--artifact", "design-mapping.md", "--approved")

    def deliver(self):
        for platform, repo, host in [("ios", self.ios, "claude"), ("android", self.android, "agy")]:
            self.call("configure-code", "--platform", platform, "--repo", repo, "--integration", host,
                      "--feature", "specs/001-reader")
            self.call("record", 3, "--platform", platform, "--artifact", f"{platform}-delivery.md",
                      "--build", f"{platform}-1")

    def test_settings_and_codex_agents_survive_host_switch(self):
        waiting = self.call("init", "--host", "codex")
        self.assertEqual(waiting["status"], "awaiting_input")
        self.assertEqual(len(list((self.workspace / ".codex/agents").glob("*.toml"))), 8)
        self.call("init", "--idea", "App with missing options", ok=False)
        self.init(mode="standard", scope="mvp")
        self.call("init", "--host", "agy")
        project = self.call("status")["project"]
        self.assertEqual((project["language"], project["mode"], project["scope"]), ("Vietnamese", "standard", "mvp"))
        self.assertEqual(project["idea"], "Ứng dụng đọc tài liệu")
        self.assertEqual(self.call("next")["phase"], 1)

    def test_figma_to_two_spec_kit_targets_and_platform_specific_revision(self):
        self.init()
        self.approve_brief()
        self.attach_and_approve_figma()
        self.deliver()
        self.call("record", 4, "--kind", "qa", "--platform", "android", "--artifact", "android-qa.md", "--build", "android-1")
        self.call("update", 2, "Update iOS toolbar")
        self.call("figma", "https://www.figma.com/design/file/Focus-Reader?node-id=2-1", "--platform", "ios")
        self.call("record", 2, "--artifact", "design-ios-v2.md", "--platform", "ios", "--approved")
        project = self.call("status")["project"]
        self.assertTrue(project["coding"]["ios"]["stale"])
        self.assertFalse(project["coding"]["android"]["stale"])
        self.assertFalse(project["qa"]["android"]["stale"])
        self.assertEqual(project["design"]["approved"]["android"]["artifact"], "design-mapping.md")
        self.assertEqual(project["coding"]["ios"]["integration"], "claude")
        self.call("configure-code", "--platform", "ios", "--repo", self.ios, "--integration", "agy",
                  "--feature", "specs/001-reader", ok=False)

    def test_release_uses_exact_build_and_requires_an_approval(self):
        self.init()
        self.approve_brief()
        self.call("design", "studio", "--wireframe", "wireframe.md")
        self.call("record", 2, "--artifact", "studio-design.md", "--approved")
        self.deliver()
        self.call("record", 4, "--kind", "listing", "--artifact", "listing.md")
        self.call("record", 4, "--kind", "qa", "--platform", "ios", "--artifact", "qa.md", "--build", "other", ok=False)
        self.call("record", 4, "--kind", "qa", "--platform", "ios", "--artifact", "qa.md", "--build", "ios-1")
        self.call("record", 4, "--kind", "published", "--platform", "ios", "--artifact", "published.md",
                  "--build", "ios-1", "--approved", ok=False)
        self.call("record", 4, "--kind", "release", "--platform", "ios", "--artifact", "release.md",
                  "--build", "ios-1", "--approved")
        self.call("record", 4, "--kind", "listing", "--artifact", "updated-listing.md")
        self.call("record", 4, "--kind", "published", "--platform", "ios", "--artifact", "published.md",
                  "--build", "ios-1", "--approved", ok=False)

    def test_missing_dependency_records_and_clears_blocker(self):
        self.init()
        # An empty PATH prevents this fixture from invoking a real dependency.
        env = dict(os.environ, PATH="")
        missing = self.call("deps", 1, "--host", "claude", ok=False, env=env)
        self.assertIn("agent-reach", missing["blockers"])
        self.assertTrue(self.call("status")["project"]["blockers"])
        tools = self.workspace / "bin"
        tools.mkdir()
        binary = tools / "agent-reach"
        binary.write_text("#!/bin/sh\nprintf '%s\\n' '{\"ok\":true}'\n", encoding="utf-8")
        binary.chmod(0o755)
        self.call("deps", 1, "--host", "claude", env=dict(env, PATH=str(tools)))
        self.assertFalse(self.call("status")["project"]["blockers"])

    def test_unrelated_phase_record_preserves_draft(self):
        self.init()
        self.approve_brief()
        self.call("update", 1, "Add tablet support")
        self.call("record", 4, "--kind", "listing", "--artifact", "listing.md")
        self.assertEqual(self.call("next")["phase"], 1)
        self.assertEqual(self.call("status")["project"]["draft"]["change"], "Add tablet support")

    def test_switching_feature_invalidates_only_target_platform(self):
        self.init()
        self.approve_brief()
        self.call("design", "studio", "--wireframe", "wireframe.md")
        self.call("record", 2, "--artifact", "studio-design.md", "--approved")
        self.deliver()
        self.call("configure-code", "--platform", "ios", "--repo", self.ios, "--integration", "claude",
                  "--feature", "specs/002-toolbar")
        project = self.call("status")["project"]
        self.assertEqual(project["coding"]["ios"]["previous_feature"], "specs/001-reader")
        self.assertTrue(project["coding"]["ios"]["stale"])
        self.assertFalse(project["coding"]["android"]["stale"])


if __name__ == "__main__":
    unittest.main()
