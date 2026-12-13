# Don't Make Me Think, Revisited — Steve Krug

*Subtitle: A Common Sense Approach to Web Usability (3rd Edition, 2014)*

*Source: the supplied book only. Statements identified as Krug's recommendations or observations are not presented as universal scientific findings; studies mentioned below are described as the book reports them.*

## 1. 30-Second Summary

Steve Krug explains how to make websites and mobile apps easy for ordinary people to understand and use, without requiring them to study an interface. His central principle is **“Don't make me think!”**: remove unnecessary questions about where users are, what they can do, and what will happen next. Because people generally scan, choose the first plausible path, and improvise rather than learn a system thoroughly, interfaces must communicate their structure and actions almost instantly. Krug translates that idea into practical guidance for visual design, navigation, home pages, mobile experiences, accessibility, and inexpensive, repeated usability testing. The ultimate test is not whether the team likes a design, but whether people can successfully use it—and whether the experience treats them considerately.

## 2. Core Arguments

1. **Clarity outweighs cleverness.** A usable screen should be self-evident or, when complexity makes that impossible, self-explanatory. Ambiguous labels, hidden controls, and unexplained behavior impose unnecessary mental work. *(Krug's principle; Chapter 1)*
2. **Design for actual behavior, not idealized behavior.** People usually scan for relevant clues, *satisfice* rather than compare every option, and *muddle through* without understanding how the system works. *(Krug's observations, informed by research he cites; Chapter 2)*
3. **A page must work at a glance.** Conventions, visual hierarchy, clear regions, recognizable controls, restrained visual noise, and scannable text help people make sense of information quickly. *(Chapters 3–5)*
4. **Make decisions easy, not merely few.** The effort and uncertainty involved in a click often matter more than click count; give users a clear scent of information and just-in-time guidance when a decision cannot be simplified. *(Krug's heuristic; Chapter 4)*
5. **Navigation is an orientation system.** It should reveal what the site contains, where the user is, where they can go, and how to start over—not merely provide links. *(Chapter 6)*
6. **First impressions establish the user's mental model.** If a home page does not immediately communicate what the site is and why it matters, people can carry the wrong interpretation into later interactions. *(Chapter 7)*
7. **Watch people use the product instead of debating preferences.** No hypothetical “Average User” can settle design arguments; early, frequent, small qualitative usability tests reveal actionable problems in context. *(Chapters 8–9)*
8. **Mobile changes the constraints, not the human principles.** Small screens, touch interaction, variable connection speeds, and discoverability problems require careful tradeoffs without sacrificing usability for aesthetics or space. *(Chapter 10)*
9. **Usability includes consideration, inclusion, and ethics.** Be candid, save users effort, provide recovery paths, make experiences accessible, and resist manipulative design. *(Chapters 11–13)*

## 3. Key Frameworks / Models / Methods

### 3.1 Krug's Three Laws of Usability — Chapters 1, 4, 5

| Law | Meaning | When to use |
|---|---|---|
| **First: Don't make me think!** | Make screens and interactions immediately comprehensible; eliminate unnecessary questions. | Any design or review decision. |
| **Second: Favor mindless, unambiguous choices.** | Users will tolerate multiple steps when each has an obvious meaning and direction. | Information architecture, navigation, onboarding, and forms. |
| **Third: Ruthlessly omit unnecessary words.** | Krug provocatively recommends cutting half the words, then half of the remainder; the second cut is an exhortation, not a literal requirement. | Interface copy, instructions, introductions, and content editing. |

**Important qualifications:** There is no universal maximum number of clicks. Extra clicks become more costly when the same path must be repeated or when pages load slowly. Krug does **not** recommend shortening substantive articles merely for brevity.

### 3.2 The Three Facts of Real-World Web Use — Chapter 2

1. **Scanning, not reading:** Users look for task-related words, recognizable patterns, and interesting signals. Longer articles and documents are exceptions, but even there reading and scanning often alternate.
2. **Satisficing, not optimizing:** Users commonly follow the first sufficiently promising choice. The concept is attributed in the book to economist **Herbert Simon**; Krug also describes **Gary Klein's** research on decision-making under pressure.
3. **Muddling through, not mastering:** Users experiment, form imperfect explanations, and repeat methods that work well enough. Successful use does not imply correct understanding.

**How to apply:** Place recognizable labels and actions where scanning users will notice them; make wrong turns recoverable; do not depend on users reading instructions or learning the intended conceptual model. **When:** From early wireframes through product evaluation.

### 3.3 Billboard Design: Six Scanning Principles — Chapter 3

1. **Exploit conventions.** Prefer familiar patterns for logos, search, navigation, commerce, and controls unless the alternative is equally obvious or valuable enough to justify learning it.
2. **Build an effective visual hierarchy.** Make important elements prominent; visually group related items; use nesting to show containment.
3. **Divide pages into clearly defined areas.** Let users distinguish content, navigation, promotions, and tools without inspecting every word.
4. **Make clickability and tappability obvious.** Use shape, placement, consistent link styling, and other perceptible cues.
5. **Reduce visual noise.** Remove shouting, disorganization, and clutter that compete with useful information.
6. **Format text for scanning.** Use descriptive headings, short paragraphs, bullets, and selective bolding of key terms; visually attach headings to the content that follows them.

**Decision rule:** **“Clarity trumps consistency.”** Internal consistency is useful, but a small inconsistency is justified when it produces a significant gain in clarity. **When:** Designing or auditing any screen with multiple content areas.

### 3.4 Mindless Choices and Information Scent — Chapter 4

- **Information scent:** The wording and appearance of a link should give users confidence that it leads toward their goal. Krug attributes the underlying information-foraging idea to **Peter Pirolli and Stuart Card**.
- **Choice quality before click minimization:** Krug's illustrative heuristic is that roughly **three easy, unambiguous clicks may be preferable to one mentally demanding click**. This is an opinionated rule of thumb, not an experimentally established ratio.
- **Just-in-time assistance:** When a decision genuinely needs explanation, guidance should be **brief, timely, and unavoidable**—visible at the moment of need, not buried in a long help page.

**When:** Category selection, account flows, forms, and navigation where users might not know which option describes them.

### 3.5 Navigation System and the Trunk Test — Chapter 6

**Core persistent navigation:**

- **Site ID:** A recognizable site logo/name, conventionally at the top, typically linking home.
- **Sections:** The primary categories representing the top level of the content hierarchy.
- **Utilities:** A small collection of important cross-cutting links, such as Help, Account, or Cart; Krug suggests roughly **four or five** prominent utility items, with less-used links in the footer.
- **Search:** A clearly recognizable search field or link, generally available across a site unless the site is very small and straightforward.

**Additional orientation cues:** Clearly placed page titles matching the links used to reach them, consistent lower-level navigation, visible current-location indicators, and breadcrumbs for deep hierarchies. Breadcrumbs should show the route from home through the hierarchy, with the current page distinguished from clickable ancestors. An occasional form or checkout page may intentionally use reduced navigation to avoid distraction.

**The Trunk Test:** Choose a page deep in the site, look at it quickly or from a distance, and check whether six things are immediately identifiable:

1. Which site is this?
2. What page am I on?
3. What are the major sections?
4. What are my options at this level?
5. Where am I in the hierarchy?
6. Where is search?

**When:** Reviewing navigation and detail pages, especially pages visitors might reach directly from a search engine or shared link.

### 3.6 The Big Bang Home-Page Test — Chapter 7

The home page should immediately answer **four questions**:

1. **What is this?**
2. **What do they have here?**
3. **What can I do here?**
4. **Why should I be here rather than somewhere else?**

It must also answer a **fifth question: Where do I start?** The principal entry points—such as Search, Browse, Sign in, or a primary task—must look like entry points.

**Ways to communicate the big picture:** A clear tagline near the site identity, a concise welcome explanation, and, when the concept needs it, a short explanatory video. Krug suggests that a useful tagline is often **six to eight words**, explains what the site does, and communicates a differentiating benefit. It should not be merely a lofty corporate motto.

**When:** Designing or testing a home page, first-run screen, landing page, or an unfamiliar offering. Krug emphasizes testing comprehension with outsiders because insiders already know what the site means.

### 3.7 Do-It-Yourself Usability Testing Loop — Chapters 8–9

**Purpose:** Find and fix meaningful usability problems, **not** establish statistical proof or determine broad market preferences.

1. **Schedule it:** Krug recommends **one morning every month**, with **three participants** and a debrief immediately afterward. For Agile teams he suggests that **two users every two weeks** can serve a similar purpose; consistency matters more than the exact cadence.
2. **Test early:** Examine competitors or an existing product before redesigning; then test sketches, wireframes, prototypes, and working pages as they emerge.
3. **Recruit pragmatically:** **“Recruit loosely and grade on a curve.”** Favor frequent testing over prohibitively exact recruitment, but include appropriate domain expertise when the tasks require it.
4. **Prepare realistic tasks:** Describe goals rather than giving navigation instructions. When possible, let participants choose relevant task details.
5. **Observe one person at a time:** Encourage thinking aloud; watch actions as well as words; do not lead participants or rescue them prematurely. Explain that the **design**, not the person, is being tested.
6. **Involve observers:** Invite designers, developers, stakeholders, and managers. Have each observer identify the **three most serious observed problems** per session.
7. **Debrief and commit:** Pool the observed problems, select roughly **ten** serious ones, rank them, and decide which fixes fit the resources available before the next test. Fix the worst problems first; do not assume the remedy is more text or another feature.
8. **Repeat:** A small number of iterations producing improvements is more useful here than one elaborate, late test.

**Illustrative one-hour session:** Welcome **4 min**, background questions **2 min**, home-page tour **3 min**, tasks **35 min**, probing **5 min**, wrap-up **5 min** (approximately 54 scheduled minutes, with transitions/buffer). Krug also discusses moderated remote and unmoderated remote tests.

**Problem triage:** Distinguish serious task blockers from **“kayak” problems**—temporary wrong turns from which people quickly recover without help or distress. Maintain a separate list of extremely easy fixes. **When:** Throughout the product lifecycle and whenever a team is stuck in opinion-driven debate.

### 3.8 Mobile Tradeoff and App-Quality Checklist — Chapter 10

- **Prioritize for small screens:** Make frequent and urgent tasks easy to reach; provide an obvious path to less common functions. Do not assume mobile users only want a reduced subset of desktop capabilities.
- **Keep routes intact:** Preserve deep links to the intended content instead of redirecting users to a mobile home page. Krug recommends providing a route to the full site when a mobile version omits content or features.
- **Preserve affordances:** Users cannot rely on desktop hover cues on touchscreens. Visible signs of tappability and editable fields must survive visual simplification and flat design.
- **Protect performance:** Avoid needless page transitions, repeated content, excessive assets, and delays; mobile connection quality can vary.
- **Evaluate app attributes:** Krug emphasizes **learnability, effectiveness, and efficiency**, and calls attention to **memorability** and **delight**. A delightful gesture-driven interface still fails if users cannot learn or later remember its core actions.
- **Test the real interaction:** Mobile testing follows the same task-and-observation logic as desktop testing, but observers should be able to understand the participant's taps and gestures. Krug's specific camera and recording setup reflects the technology available when he wrote the book.

**When:** Mobile sites, native apps, responsive layouts, interaction design, and mobile testing.

### 3.9 Reservoir of Goodwill — Chapter 11

Krug proposes a **metaphor**, not a measured formula: each user arrives with some amount of goodwill, and each considerate or frustrating interaction raises or lowers it. The starting level varies by person and situation; one serious annoyance can exhaust it.

| Drains goodwill | Restores goodwill |
|---|---|
| Hiding prices, shipping fees, support contacts, or relevant updates | Answering likely questions plainly and candidly |
| Requiring arbitrary input formats or unnecessary personal information | Accepting reasonable input and saving users steps |
| Obstructing tasks with promotions, excessive forms, or false sincerity | Making the primary tasks easy and showing genuine effort |
| Confusing errors or an amateurish, cluttered experience | Clear recovery paths, useful support, and an apology when necessary |

**When:** Evaluating task flows, error states, customer support, registration, promotions, and trust-sensitive interactions.

### 3.10 Accessibility: Four Immediate Actions — Chapter 12

1. **Fix usability problems that confuse everyone.** Inaccessible confusion is often even harder to recover from.
2. **Understand assistive-technology users.** Krug recommends watching screen-reader users and highlights a paper by **Mary Theofanos and Janice (Ginny) Redish**, who observed **16 blind users**. One finding reported in the book: these users often scan rapidly by listening for relevant beginnings of links, lines, and headings.
3. **Learn the fundamentals.** Krug recommends an accessibility book and familiarity with real users' experiences rather than treating automated validation as sufficient.
4. **Implement high-impact basics:** Appropriate descriptive `alt` text (and empty `alt=""` for decorative images), meaningful heading levels, associated form labels, a **Skip to Main Content** link, keyboard access, sufficient contrast, and accessible templates.

**When:** From the start of content and interface design, and during ongoing audits. Krug is explicit that these are a starting point, **not** a guarantee that all accessibility needs have been met.

### 3.11 Building Support for Usability and Resisting Manipulation — Chapter 13

- **Show, don't just argue:** Invite managers to watch a live usability test; if they cannot attend, show short, relevant recordings.
- **Begin with a small win:** Test an easily improved interaction, fix it, and demonstrate the improvement when feasible.
- **Test competitors:** A less politically charged way to reveal usability lessons and engage stakeholders.
- **Apply empathy inside the organization:** Understand management pressures; be a helpful collaborator rather than declaring yourself the sole authority.
- **Maintain ethical boundaries:** Persuasion can be legitimate, but disguising opt-ins, misleading people into downloads, and similar deception are not usability advocacy. Krug distinguishes testing whether something works from market research into whether people want it.

**When:** Introducing user-centered practices in a team without dedicated usability support or confronting pressure to prioritize manipulation over users' interests.

## 5. Key Terms & Concepts

| Term | Short definition | Chapter |
|---|---|---|
| Usability | A person with ordinary or less-than-ordinary ability can accomplish a goal without more trouble than it is worth. | Introduction |
| Self-evident | Understandable on sight with effectively no interpretation required. | 1 |
| Self-explanatory | Understandable with only a small amount of thought, aided by clear cues and wording. | 1 |
| Cognitive workload | Mental effort imposed by questions and ambiguities that distract from the task. | 1 |
| Scanning | Skimming pages for relevant terms and visual signals instead of reading line by line. | 2 |
| Satisficing | Selecting the first option that appears good enough rather than finding the optimum. | 2 |
| Muddling through | Using a system through guesses and workable habits without fully understanding it. | 2 |
| Convention | A familiar design pattern that users can recognize without instruction. | 3 |
| Visual hierarchy | Visual prominence, grouping, and nesting that communicate importance and relationships. | 3 |
| Visual noise | Shouting, clutter, or disorganization that interferes with finding useful information. | 3 |
| Mindless choice | A decision whose meaning and likely outcome are immediately apparent. | 4 |
| Information scent | Clues suggesting that a link or path will lead toward the desired information. | 4 |
| Happy talk | Content-light introductory or self-congratulatory prose that distracts from the task. | 5 |
| Persistent/global navigation | Navigation elements consistently available throughout a site. | 6 |
| Site ID | The recognizable logo/name identifying which site the visitor is on. | 6 |
| Sections | Links representing the top-level categories of a site. | 6 |
| Utilities | Cross-cutting links such as Help, Account, Sign in, or Cart. | 6 |
| Breadcrumbs | A path of hierarchy links from Home to the current page. | 6 |
| “You are here” indicator | A visible marker showing the user's present location in navigation. | 6 |
| Trunk Test | A quick check of whether an arbitrary page clearly communicates its identity and navigation. | 6 |
| Tagline | A brief statement near the site identity communicating purpose and distinguishing benefit. | 7 |
| Big Bang Theory of Web Design | The idea that users' first moments and interpretations powerfully shape later understanding. | 7 |
| Average User myth | The mistaken assumption that there is one representative set of web behaviors or preferences. | 8 |
| Focus group | A discussion used to learn attitudes, wants, and responses to concepts. | 9 |
| Usability test | Observation of one person trying representative tasks with a design or product. | 9 |
| Thinking aloud | Asking participants to verbalize their thoughts while using the interface. | 9 |
| Kayak problem | A small wrong turn that users recognize and recover from without significant trouble. | 9 |
| Mobile First | Starting with a prioritized small-screen design before adding features for larger screens. | 10 |
| Affordance | In Krug's usage, a visible clue indicating how an interface element can be used. | 10 |
| Learnability | Ease of figuring out how to use an app. | Introduction, 10 |
| Memorability | Ease of remembering how to use an app after time away. | Introduction, 10 |
| Delight | A sense of pleasure, surprise, or impressive capability in a product experience. | Introduction, 10 |
| Reservoir of goodwill | Krug's metaphor for a user's limited, variable willingness to tolerate friction. | 11 |
| Accessibility | Making a product usable by people with disabilities, including assistive-technology users. | 12 |
| User-Centered Design (UCD) | Designing the right product and ensuring people can use it. | 13 |
| User Experience (UX) | A wider perspective covering user needs across the product's full lifecycle. | 13 |

## 7. Action Items

### Immediate interface audit

- [ ] Open the product's first screen and identify every label, control, or state whose meaning is not obvious.
- [ ] Replace clever or internal terminology with terms users are likely to look for.
- [ ] Check that clickable/tappable elements visibly differ from static text or decoration.
- [ ] Give each screen one clear name and a hierarchy that distinguishes primary content from secondary material.
- [ ] Remove unnecessary marketing introductions, redundant instructions, and visual clutter.
- [ ] Reformat longer interface text with informative headings, short paragraphs, bullets, and carefully chosen emphasis.
- [ ] Review each multi-step decision: Does every option clearly indicate what follows? Add short, timely help only where essential.

### Navigation and first impressions

- [ ] Apply the six-question **Trunk Test** to an inner page; verify identity, location, choices, and search.
- [ ] Verify that destinations match the labels users clicked and that there is a reliable route home or back.
- [ ] Check secondary and deeper navigation, not only the top level.
- [ ] Ask someone unfamiliar with the product the home page's four big-picture questions plus **Where do I start?**
- [ ] Make primary entry points more obvious than promotions; resist adding another prominent item without considering the cost.

### Test-and-improve cycle

- [ ] Schedule a recurring short testing session rather than waiting for a release milestone.
- [ ] Prepare realistic tasks using prototypes or current screens; include tasks that matter most to users.
- [ ] Observe about three participants individually, asking them to think aloud without leading them.
- [ ] Invite stakeholders to observe; have them each record their three most serious witnessed problems.
- [ ] Debrief immediately, rank the serious issues, assign feasible fixes, and retest in the next round.
- [ ] Distinguish genuine task obstacles from momentary **kayak** problems and unvalidated feature requests.

### Mobile, accessibility, and trust

- [ ] On mobile, verify that important tasks are reachable, touch affordances are visible, performance is tolerable, and links reach the intended content.
- [ ] Test whether unfamiliar users can learn and later recall core interactions, especially gestures.
- [ ] Check headings, image alternatives, form labels, keyboard operation, skip links, and text contrast.
- [ ] Make prices, support paths, constraints, errors, and likely user questions straightforward to find and understand.
- [ ] Remove manipulative opt-ins or misleading controls; provide obvious ways to recover from mistakes.

## 8. Critique & Limitations

**Strengths — assessment grounded in the book:**

- **A coherent principle with practical tests.** The same question—whether users understand and can act without needless effort—connects copywriting, visual design, navigation, mobile, and usability testing.
- **A strong corrective to design-by-opinion.** The focus on observing actual behavior is more actionable than debating personal preferences.
- **Feasible for small teams.** Regular testing with a few participants, immediate prioritization, and small fixes lower the barrier to making progress.
- **Recognizes the full human experience.** Goodwill, accessibility, and ethical treatment complement interface clarity rather than being treated as decorative extras.

**Limitations and qualifications — assessment grounded in the book:**

- **Some prescriptions are heuristics rather than universal findings.** The relative value of three easy clicks, three test participants per round, and six-to-eight-word taglines are Krug's practical advice, not guarantees applicable in every context. Krug repeatedly acknowledges exceptions.
- **Small qualitative tests do not establish population-level effects.** The author explicitly distinguishes finding problems from statistical proof and warns against using usability testing to answer market-desirability questions.
- **The book emphasizes general principles over exhaustive technical guidance.** It intentionally avoids many detailed implementation rules; its accessibility section presents an effective starting list, not full coverage.
- **Some mobile mechanics and technology examples belong to the book's time.** The author's camera-based mobile-testing setup, device capabilities, and examples are historically situated. The enduring claims are about constraints, affordances, clarity, learning, and observing actual users.
- **Tradeoffs remain unresolved without context.** The author does not promise a correct universal balance between business goals, innovation, content density, and immediate simplicity; testing and conscious choices are needed.

**Evidence boundary:** Krug draws on professional observation, illustrative site walkthroughs, and outside research he names (including Simon, Klein, early-impression research, eye-tracking research, Nielsen, and Theofanos/Redish). These differ in evidentiary strength. The book is a practitioner guide, not a single controlled study proving every recommendation.
