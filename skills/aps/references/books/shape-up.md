# Shape Up: Stop Running in Circles and Ship Work that Matters – Ryan Singer

## 1. 30-Second Summary

*Shape Up* describes Basecamp's approach to shipping meaningful software without endless backlogs, overplanning, or uncontrolled scope. Projects move through **Shaping** (define a bounded, feasible solution), **Betting** (commit a team for a finite period), and **Building** (deliver an integrated result). Its central principle is **fixed time, variable scope**: decide how much an idea is worth, design within that appetite, and cut nonessential work rather than continually extending deadlines. The book primarily addresses the risk of **not shipping**, rather than the separate question of whether an idea is worth building in the first place.

## 2. Core Arguments

1. **Shape before committing.** Raw requests are too vague, while pixel-level specifications constrain the builders. Define the essential solution and its limits while leaving implementation details open.
2. **Appetites are more useful than estimates for shaping.** First decide how much time a problem deserves; then invent a solution that fits, instead of treating an initially proposed design as fixed.
3. **Time boxes need genuine stopping rules.** Basecamp's usual bet lasts **six weeks**, with no automatic extension if the project fails to ship; this **circuit breaker** caps its downside.
4. **Protect deep work.** The organization commits an integrated team exclusively to the bet rather than interrupting it to handle every new request.
5. **Prioritize live opportunities, not a backlog.** Consider a handful of shaped pitches at each betting table. Old ideas return only when someone has reason to advocate for them again.
6. **Assign outcomes, not tickets.** Designers and programmers own the whole project, discover necessary tasks, and adjust scope as reality becomes clear.
7. **Integrate early.** A small, working vertical slice is more valuable than several disconnected components whose integration is postponed until the deadline.
8. **Track uncertainty, not completion percentages.** The **Hill Chart** distinguishes unsolved **uphill** work from understood **downhill** execution.
9. **Scope will grow unless constantly challenged.** Preserve the core user benefit and code/design quality while removing peripheral features and edge cases.
10. **Finish with a clean slate.** Cool-down and deliberate new bets prevent bugs, feedback, and follow-up requests from becoming endless obligations.

**Evidence status:** These are Singer's principles, illustrated by Basecamp experiences and examples—not conclusions from controlled comparative studies presented in the book.

## 3. Key Frameworks / Models / Methods

### A. Shape → Bet → Build

| Phase | Question | Output | Main risk reduced |
|---|---|---|---|
| **Shaping** | What useful solution fits our willingness to invest? | A **pitch** with boundaries and resolved major risks | Vagueness and hidden complexity |
| **Betting** | Which opportunity matters enough now? | A finite, protected commitment and assigned team | Bad commitments and endless work |
| **Building** | How can we finish the core result? | Integrated, deployed product **scopes** | Late integration, unknowns, scope creep |

Shapers can explore future ideas while builders work on already selected projects. These are **separate tracks**, not a conveyor belt: a shaped idea can be shelved or rejected. **Use:** to coordinate idea selection and execution without prematurely promising every requested feature.

### B. Four steps and three properties of shaping

**Well-shaped work is:** **rough** (not visually or technically overprescribed), **solved** (the main elements and flow form a credible solution), and **bounded** (time and exclusions are explicit).

1. **Set boundaries:** Start from a raw idea, establish a concrete problem and an **appetite**.
2. **Find the elements:** Sketch the minimum interactions and components.
3. **Address risks and rabbit holes:** Check assumptions, patch difficult cases, and remove unnecessary features.
4. **Write the pitch:** Turn the shaped concept into an intelligible proposal.

**Use:** before asking a team to deliver within a fixed period. Shaping demands interaction-design, technical, and business judgment, often from one senior generalist or a small collaboration.

### C. Appetite: fixed time, variable scope

**Appetite** measures what a project is *worth spending*, not an estimate of how long a complete feature would take.

- **Small batch:** typically **one to two weeks** per project; several may fit in one cycle.
- **Big batch:** one project occupying a team for **six weeks**.
- **Standard team:** one designer and one or two programmers, with QA typically involved later.

**Estimation:** predefined design → predicted time. **Appetite:** chosen time → tailored design. When an idea is too big, narrow the underlying problem or choose a valuable, self-contained subproblem. **Use:** for features and redesigns whose full conventional scope exceeds their value.

### D. Breadboarding versus fat marker sketching

| Technique | Elements | Purpose / when to use |
|---|---|---|
| **Breadboard** | **Places** (underlined screens/dialogs), **affordances** (buttons, fields, informative text below a place), and **connection lines** (arrows) | Trace user flows and behavior without deciding layout or styling |
| **Fat marker sketch** | Thick, deliberately imprecise shapes and labels | Explore spatial layout where two-dimensional arrangement is part of the solution |

Both are intentionally less precise than wireframes: they let shapers explore alternatives quickly while preserving designers' freedom. **Example:** Breadboarding Autopay showed that adding a checkbox to an existing invoice-payment form avoided new onboarding and account-management flows.

### E. De-risking: rabbit holes and boundaries

A **rabbit hole** is an unresolved technical, design, or dependency problem that may consume many times the intended effort. The author contrasts well-shaped, comparatively **thin-tailed** risk with projects exposed to long overruns; this is a conceptual analogy, not a measured formula.

**Method:** Slowly replay a representative use case → question implementation assumptions → **patch** a risky decision with a simpler rule → declare distracting use cases **out of bounds** → **cut back** extras → check feasibility **within the appetite** with technical experts. **Use:** before betting, especially when one unknown could derail the cycle.

**Example:** For To-Do Groups, Basecamp kept the existing completed-item presentation and merely added group names, avoiding a much larger redesign of completed-item behavior.

### F. The five-ingredient pitch

1. **Problem:** Specific failure or customer story, establishing the current **baseline**.
2. **Appetite:** The amount of time the idea deserves.
3. **Solution:** Key elements and flow, explained through text and rough sketches.
4. **Rabbit holes:** Particular risky details and chosen workarounds.
5. **No-gos:** Explicitly excluded functionality or cases.

Post pitches for **asynchronous** reading and discussion before the betting table; diagrams should clarify the concept without becoming a pixel-perfect specification. **Use:** both to seek a commitment and to orient the eventual team.

### G. Betting rhythm and circuit breaker

```text
   6-week building cycle       2-week cool-down
[ protected project work ] → [ bugs, exploration, betting table ] → next cycle
     Shapers prepare potential future pitches in parallel.
```

- **Betting table:** A small empowered group examines a few new or deliberately revived pitches, evaluates business importance and staffing, and commits **one cycle at a time**.
- **Payout:** Each bet aims at a meaningful finished result, not simply time spent.
- **Uninterrupted time:** Teams are not diverted for routine requests; serious crises are exceptions.
- **Circuit breaker:** An unfinished bet **does not receive automatic extra time**. Rethink it, reshape it, or propose another bet.
- **Cool-down:** Basecamp allocates **two weeks** between cycles to bugs, exploration, and planning. Small-batch teams may schedule their own projects within the six-week period.
- **Bug policy:** Handle routine bugs in cool-down, larger fixes through deliberate bets, and periodically a dedicated **bug smash** (roughly annually at Basecamp).

**Use:** where stable allocation and reduced planning overhead are more valuable than continuous reprioritization.

### H. Product modes: existing versus new products

| Situation | Expected outcome of one cycle |
|---|---|
| **Existing product** | Ship the shaped feature to customers |
| **R&D mode** for a new product | Senior people spike essential ideas and architecture; **learning**, not shipment, is the goal |
| **Production mode** | With foundations established, teams build shaped features and merge finished work into the main codebase |
| **Cleanup mode** | Loosen team boundaries, fix must-haves, integrate continuously, and reduce launch scope; preferably **no more than two cycles** |

Even during new-product development, each cycle is a separate bet. **Use:** match commitments to what is knowable at the current maturity level; do not demand conventional customer shipment from fundamental R&D.

### I. Vertical slices and scope mapping

**First build one integrated piece**, combining enough UI and code to click through and test real behavior. Choose something **core**, **small enough to finish in days**, and **novel enough to eliminate uncertainty**. Stub peripheral screens or backend functionality when necessary; make it work before polishing.

Next discover **scopes**: natural, independently finishable parts of the project that contain related design and programming tasks. Do not invent a complete task map at kickoff; scopes commonly become clear after the first week of real work.

- **Layer cake:** UI surface and underlying technical work are roughly proportional; one integrated scope works well.
- **Iceberg:** One technical layer is disproportionately difficult; isolate independently finishable concerns and question unnecessary complexity.
- **Chowder:** A small catch-all list; if it grows past roughly **three to five** tasks, reconsider scope boundaries.
- **`~` nice-to-have:** Mark optional tasks with a tilde so they can be left undone without preventing the scope from finishing.

**Use:** whenever role-based task lists hide whether any meaningful part of the product is actually finished.

### J. Hill Chart: unknown → known → done

```text
UPHILL                           DOWNHILL
Unknowns → test an approach → peak → execute understood tasks → Done
                                   ^
                        Major unknowns resolved
```

Place each **scope** on a hill. **Uphill** means finding and validating a solution; reaching the **peak** means enough hands-on work has been done to trust the approach; **downhill** means executing known work. Historical updates show movement or stagnation without asking for percentage-complete estimates. A stuck scope may need help—or division into smaller scopes.

**Use:** to report progress and prioritize. Move **important, risky scopes uphill first**; ordinary finishing work can wait. Merely imagining an approach is not equivalent to validating it in working code or design.

### K. Scope hammering and the stopping rule

Compare the result to the customer's **baseline** (today's workaround), not a perfect hypothetical design. For each new item, ask: **Must we have it? Can we ship without it? Is it a pre-existing limitation? How often does it affect our core customers, and with what impact?**

**Must-haves** are required to finish a scope; **nice-to-haves** (`~`) can be omitted. Designers and programmers own basic quality and tests; **QA** investigates edge cases, which become must-haves only if justified. An extension is **rare** and should be considered only if remaining items are truly essential and **entirely downhill**; unsolved uphill problems belong back in shaping.

**Use:** throughout building, particularly near a deadline. Reduce the *breadth* of what is done, not standards on the essential experience.

## 5. Key Terms & Concepts

| Term | Short definition | Chapter |
|---|---|---|
| **Shaping** | Making a raw idea concrete, feasible, and bounded before commitment. | 1–6 |
| **Appetite** | Time worth spending on a project, as opposed to an estimate. | 3 |
| **Fixed time, variable scope** | Adapt the chosen solution to the available time box. | 3, 14 |
| **Baseline** | What the customer does without the proposed feature. | 3, 14 |
| **Breadboard** | Places, affordances, and connections without visual styling. | 4 |
| **Affordance** | User action or interface information supporting an action. | 4, 11 |
| **Fat marker sketch** | Deliberately low-fidelity visual arrangement. | 4 |
| **Rabbit hole** | Unresolved complexity that could cause a major overrun. | 5 |
| **Pitch** | Proposal covering Problem, Appetite, Solution, Rabbit holes, No-gos. | 6 |
| **Bet / Betting table** | Finite project commitment / meeting choosing the next cycle's bets. | 7–9 |
| **Cycle / Cool-down** | Protected **six-week** building period / **two-week** unscheduled interval. | 8 |
| **Small batch / Big batch** | **1–2-week** projects grouped into a cycle / one full-cycle project. | 3, 8 |
| **Circuit breaker** | Default nonextension of projects that miss the cycle. | 8, 14 |
| **R&D / Production / Cleanup** | New-product modes for exploration, systematic building, and launch preparation. | 9 |
| **Imagined / Discovered tasks** | Work anticipated before implementation / revealed by doing the work. | 10 |
| **Vertical slice** | One integrated, working portion of functionality. | 11 |
| **Scopes** | Independently finishable units spanning related design and programming tasks. | 12 |
| **Layer cake / Iceberg** | Scope with proportionate UI/backend work / one with disproportionately complex layers. | 12 |
| **Chowder** | Small list of unrelated loose tasks, ideally no more than **3–5**. | 12 |
| **Hill Chart** | Map of scopes moving from uncertain to solved to finished. | 13 |
| **Uphill / Downhill** | Solving unknowns / executing an established solution. | 13 |
| **Must-have / Nice-to-have** | Required to finish a scope / optional task marked with `~`. | 12, 14 |
| **Scope hammering** | Repeatedly removing peripheral work to meet the appetite. | 14 |
| **Time horizon** | Duration whose deadline is felt from the beginning; **six weeks** at Basecamp. | 8 |

## 7. Action Items

*Checklist adapted directly from practices in the book.*

### Shape the opportunity
- [ ] Describe one specific user problem and **baseline** workaround.
- [ ] Select an **appetite** before designing the solution; narrow vague, oversized proposals.
- [ ] Draw a **breadboard** or **fat marker sketch** of the essential elements.
- [ ] Walk the use case; patch technical or design **rabbit holes** and specify exclusions.
- [ ] Write the **five-part pitch**, understandable without a live meeting.

### Make the bet
- [ ] Compare a **small set of pitches** on problem importance, appetite, solution, timing, and staffing.
- [ ] Give an integrated team one **uninterrupted, finite** commitment and a meaningful expected result.
- [ ] Make the **circuit breaker** explicit; avoid automatic carryover and backlog grooming.

### Build and finish
- [ ] Give the team ownership of the **whole project** and time to discover tasks.
- [ ] Ship an early **core, small, novel vertical slice** before building everything else.
- [ ] Discover natural, mixed-role **scopes**; split scopes that hide unknowns.
- [ ] Track uncertainty with the **Hill Chart** and attack the riskiest uphill work first.
- [ ] Mark `~` optional items; **hammer scope** against the customer baseline.
- [ ] Include core tests and serious fixes; **deploy within the cycle** or deliberately reconsider the bet.
- [ ] Use cool-down for ordinary bugs and exploration, and reshape important post-release feedback as **new** pitches.

## 8. Critique & Limitations

**Strengths documented in the book:** The system connects up-front risk reduction, finite commitments, autonomous implementation, uncertainty tracking, and disciplined release decisions. It includes concrete cases (Dot Grid, Autopay, To-Do Groups, client access, drafts, HEY) and offers ways to adapt its practices to differently sized teams.

**Limits acknowledged or evident in the book:**

- **Not a complete discovery method:** The author explicitly sets aside the problem of *building the wrong thing* to focus on shipping reliably.
- **Basecamp-specific structure:** Six-week cycles, two-week cool-downs, and senior-led betting depend on team size, available capacity, and leadership support; the appendices permit informal variations.
- **Experienced shaping required:** Technical, design, and strategic judgment must remove the important unknowns before a bet; a poorly shaped project can still fail.
- **Not all work fits standard shipping cycles:** New-product **R&D mode** intentionally prioritizes learning over a customer-facing release, while cleanup temporarily relaxes normal structure.
- **Judgment remains unavoidable:** Emergencies, edge-case severity, scope cuts, and rare extensions are not reducible to mechanical rules.
- **Evidentiary limit:** Examples are practitioner accounts and internal observations, not a controlled comparison of Shape Up's effectiveness against alternative methods.

**Overall:** The transferable principles are **shape bounded work, bet finite time, expose unknowns early, and finish the essential outcome**—not mandatory imitation of every Basecamp ritual.
