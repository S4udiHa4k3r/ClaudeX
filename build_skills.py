#!/usr/bin/env python3
"""Generate the ClaudeX skill library.

Each entry below is a real, self-contained skill. Running this script writes
skills/<slug>/SKILL.md for every one, plus a catalog grouped by category.
"""
import os, pathlib, textwrap

ROOT = pathlib.Path(__file__).parent
SKILLS_DIR = ROOT / "skills"

# (category, slug, title, description, body)
SKILLS = [
# ---------------- DESIGN ----------------
("Design","logo-design","Logo Design","Use when the user wants a logo, app icon, or brand mark.",
 "Make marks that look designed, not generated.\n\n- Pick ONE idea tied to meaning (eye=watcher, shield=defense, flow=pipeline).\n- Keep it flat and minimal with strong negative space; avoid heavy glow.\n- Default to a dark theme: near-black background, one confident accent or a monochrome metallic gradient.\n- Write the SVG by hand, then rasterize and LOOK at the PNG before delivering (`cairosvg`).\n- Deliver a square icon AND a horizontal lockup; offer 1-2 variants.\n- Never trace a copyrighted or branded mark; build an original in the same spirit."),
("Design","color-palette","Color Palette","Use when choosing colors, building a palette, or fixing clashing colors.",
 "Build palettes that are legible and cohesive.\n- Start from one base hue; derive accents with consistent saturation/lightness steps.\n- Lock a neutral ramp (5-7 greys) for text, borders, and backgrounds.\n- Check contrast: body text >= 4.5:1, large text/UI >= 3:1.\n- Reserve ONE saturated accent for calls to action; don't let colors compete.\n- Provide light and dark variants and name tokens by role (bg, surface, text, accent), not by color."),
("Design","typography-pairing","Typography Pairing","Use when choosing or pairing fonts, or setting type for a page or deck.",
 "Pair fonts with intent.\n- Use at most two families: one for headings, one for body; or one family in two weights.\n- Pair by contrast (a geometric sans with a humanist serif), not by similarity.\n- Set a type scale (e.g. 1.25 ratio) and stick to it.\n- Body 16-18px, line-height 1.5-1.6, measure 60-80 characters.\n- Prefer system or open fonts for performance; name the fallbacks."),
("Design","poster-design","Poster & Flyer","Use when making a poster, flyer, or printable graphic.",
 "- Decide the ONE message and make it the largest element.\n- Build a clear hierarchy: hook, supporting detail, call to action.\n- Use a strong grid and generous margins; align everything.\n- Limit to 2 fonts and a tight palette.\n- Keep print in mind: CMYK-safe colors, bleed, 300dpi for raster."),
("Design","ui-mockup","UI Mockup","Use when mocking up an app screen, page, or UI flow.",
 "- Start from the user's goal and the primary action on the screen.\n- Lay out with a spacing scale (4/8px); align to a grid.\n- Show real content, not lorem ipsum, so density is honest.\n- Include empty, loading, and error states, not just the happy path.\n- Annotate interactions and note responsive behaviour."),
("Design","design-system","Design System","Use when creating or auditing a design system or component library.",
 "- Define tokens first: color, space, type, radius, shadow, motion.\n- Document each component's variants, states, and accessibility notes.\n- Flag hardcoded values that should be tokens.\n- Keep naming role-based and consistent across code and design.\n- Provide usage do/don't examples per component."),
("Design","icon-set","Icon Set","Use when designing a set of icons or a single custom icon.",
 "- Fix a grid and keyline shapes so icons feel like a family.\n- Keep stroke width, corner radius, and optical size consistent.\n- Design on a 24px grid with 2px padding; test at 16px.\n- Favor simple, recognizable metaphors over clever ones.\n- Export optimized SVG; remove editor cruft."),
("Design","slide-design","Slide Design","Use when designing slides or improving an existing deck's look.",
 "- One idea per slide; the title states the takeaway, not the topic.\n- Use a consistent master: margins, type scale, accent color.\n- Prefer a chart or diagram over a bullet wall; max ~6 lines of text.\n- Keep contrast high for projection; avoid tiny fonts.\n- End sections with a clear transition or summary slide."),
# ---------------- PUBLISH ----------------
("Publish","repo-launch","Repo Launch","Use to start, scaffold, or publish a new open-source project or repo.",
 "Turn an idea into a finished, published repo.\n- Scaffold for the language: source, tests, manifest, LICENSE, .gitignore, CI.\n- Write real, tested code - not stubs - and make tests pass.\n- Add a flat dark SVG logo and banner (see logo-design) and a strong README (see readme-forge).\n- git init, commit, branch main. If the API can't create the repo, have the user make an EMPTY repo and paste the URL, then push.\n- Hand back an About description and a comma-separated Topics list to paste."),
("Publish","readme-forge","README Forge","Use when writing a README or making a repo's front page impressive.",
 "- Centered banner + one-line pitch, then badges (CI, language, license).\n- 'Why': the problem in 2-3 sentences, then what it does.\n- Install (copy-paste), Usage with REAL tested output, config reference.\n- Architecture sketch, project tree, roadmap checkboxes.\n- Responsible-use note for security tools; license; footer with topics.\n- Clean style: no emojis, no em-dashes unless asked."),
("Publish","landing-page","Landing Page","Use when building a product or project landing page.",
 "- Above the fold: a clear headline (the outcome), a subhead, and one primary CTA.\n- Follow with problem, solution, proof, and a repeated CTA.\n- One self-contained HTML file; responsive; fast; accessible.\n- Keep copy concrete and benefit-led; avoid filler.\n- Never fabricate testimonials, logos, or metrics."),
("Publish","blog-post","Blog Post","Use when drafting or publishing a technical or general blog post.",
 "- Open with the reader's problem or a sharp hook, not a preamble.\n- One idea per section; use descriptive headings.\n- Show code/examples that run; explain the why, not just the how.\n- Close with a takeaway and a next step.\n- Add a title, meta description, and 3-5 tags."),
("Publish","seo-optimize","SEO Optimize","Use when improving a page or post for search visibility.",
 "- Target one primary intent/keyword per page; put it in title, H1, and first 100 words.\n- Write a compelling <=155-char meta description.\n- Use descriptive headings and internal links; add alt text.\n- Ensure fast load, mobile layout, and clean URLs.\n- Add structured data (JSON-LD) where it fits; never keyword-stuff."),
("Publish","changelog","Changelog","Use when writing a changelog or release notes.",
 "- Group by Added / Changed / Fixed / Removed / Security.\n- Lead each entry with the user impact, not the commit text.\n- Link issues/PRs; note breaking changes loudly with migration steps.\n- Keep newest on top with a date and version.\n- Follow Keep a Changelog + semantic versioning."),
# ---------------- RESEARCH ----------------
("Research","deep-research","Deep Research","Use for multi-source research that must be synthesized into a report.",
 "- Break the question into sub-questions; plan sources before searching.\n- Prefer primary sources; corroborate surprising claims across 2+ independent ones.\n- Track each claim's source; separate fact from inference.\n- Synthesize into themes, not a source-by-source dump.\n- State uncertainty and what would change the conclusion."),
("Research","literature-review","Literature Review","Use when reviewing papers, studies, or prior art on a topic.",
 "- Define scope and inclusion criteria up front.\n- For each source capture: claim, method, sample, limitations.\n- Group by theme and note agreements, conflicts, and gaps.\n- Weigh evidence by method quality, not vote-counting.\n- End with open questions and the strongest current consensus."),
("Research","competitive-analysis","Competitive Analysis","Use when comparing products, tools, or competitors.",
 "- Fix the evaluation criteria first (features, price, fit, risk).\n- Build a comparison matrix; keep rows identical across options.\n- Separate facts from marketing claims; verify key specs.\n- Call out the best fit per use case, with trade-offs.\n- Note what you could not verify."),
("Research","fact-check","Fact Check","Use when verifying a claim, quote, statistic, or news item.",
 "- Find the primary source; don't stop at an aggregator.\n- Check date, context, and whether the claim is current.\n- Look for the strongest contrary evidence, not just confirmation.\n- Rate as supported, disputed, or unverifiable, with the sources.\n- Never present a projection or a leader as a final result."),
("Research","source-vetting","Source Vetting","Use when judging whether a source is trustworthy.",
 "- Identify the author, publisher, funding, and date.\n- Prefer primary and peer-reviewed over secondary and SEO content.\n- Check for citations you can follow and corroboration elsewhere.\n- Watch for conflicts of interest and emotional framing.\n- Downgrade anonymous or circular sourcing."),
# ---------------- INSPECT / SCAN ----------------
("Inspect","secrets-scan","Secrets Scan","Use when checking code or a repo for leaked credentials before committing.",
 "- Scan for API keys, tokens, private keys, passwords, and .env files.\n- Match known key formats and high-entropy strings.\n- Check staged diffs and history, not just the working tree.\n- Report file, line, and secret type; never print the full secret.\n- Recommend rotation + a pre-commit hook to prevent recurrence."),
("Inspect","dependency-audit","Dependency Audit","Use when checking dependencies for vulnerabilities or supply-chain risk.",
 "- Enumerate direct and transitive deps and pin versions.\n- Cross-check against known-vulnerability data; flag by severity.\n- Watch for typosquats, abandoned packages, and dependency confusion.\n- Produce an SBOM; recommend minimal safe upgrades.\n- Note anything you could not resolve."),
("Inspect","code-review","Code Review","Use when reviewing a diff or PR for correctness, security, and clarity.",
 "- Read the change against its intent; check edge cases and error paths.\n- Flag injection, auth, and data-exposure risks first.\n- Look for N+1 queries, needless allocations, and race conditions.\n- Prefer concrete, minimal suggestions over style nits.\n- Rank findings by severity; separate must-fix from nice-to-have."),
("Inspect","accessibility-audit","Accessibility Audit","Use when auditing a UI or page for accessibility (WCAG).",
 "- Check color contrast, focus order, and keyboard operability.\n- Verify alt text, labels, roles, and landmark structure.\n- Ensure target sizes and motion-reduction preferences.\n- Test with a screen-reader mental model, not just visually.\n- Report by WCAG criterion with a concrete fix each."),
("Inspect","link-checker","Link Checker","Use when validating links in a doc, site, or README.",
 "- Collect every link; dedupe.\n- Check for 4xx/5xx, redirects, and cross-host moves.\n- Flag http that should be https and broken anchors.\n- Report status per link with the final URL.\n- Suggest replacements for dead links where obvious."),
("Inspect","license-scan","License Scan","Use when checking the licenses of dependencies for compatibility.",
 "- List each dependency and its license.\n- Flag copyleft (GPL/AGPL) against a permissive project.\n- Note missing or ambiguous licenses.\n- Summarize obligations (attribution, source disclosure).\n- Recommend a NOTICE file and allowed-license policy."),
# ---------------- THINKING ----------------
("Thinking","first-principles","First Principles","Use when a problem is tangled and you need to reason from fundamentals.",
 "- State the goal and strip away assumptions and analogies.\n- Decompose to facts that must be true.\n- Rebuild a solution from those facts, not from how it's usually done.\n- Test each step against reality.\n- Name which assumptions, if wrong, break the conclusion."),
("Thinking","devils-advocate","Devil's Advocate","Use when a plan or belief needs stress-testing before committing.",
 "- Argue the strongest case AGAINST the current plan.\n- List failure modes and who/what they hurt.\n- Find the disconfirming evidence a believer would skip.\n- Separate fatal objections from survivable ones.\n- End with what would have to be true for the plan to still win."),
("Thinking","decision-matrix","Decision Matrix","Use when choosing between options against multiple criteria.",
 "- List options as rows, criteria as columns.\n- Weight criteria by importance before scoring.\n- Score each cell on a fixed scale; keep it honest.\n- Compute weighted totals but sanity-check the winner.\n- State the trade-off the ranking hides."),
("Thinking","root-cause","Root Cause (5 Whys)","Use when diagnosing why something failed, not just what failed.",
 "- State the problem precisely with evidence.\n- Ask 'why' repeatedly until you reach a cause you can act on.\n- Distinguish the trigger from the underlying condition.\n- Verify the chain backwards: does fixing the root prevent recurrence?\n- Propose a fix and a guardrail."),
("Thinking","mental-models","Mental Models","Use when you want sharper framing for a decision or analysis.",
 "- Pick 2-3 models that fit (incentives, second-order effects, base rates, opportunity cost).\n- Apply each to the situation and note what it reveals.\n- Look for where models disagree; that's the real question.\n- Avoid forcing a model that doesn't fit.\n- Conclude with the decision the models jointly support."),
("Thinking","pre-mortem","Pre-mortem","Use before launching something, to surface risks early.",
 "- Imagine it's six months later and the project failed.\n- Write the story of how it failed, concretely.\n- Rank the causes by likelihood and impact.\n- Add a mitigation or early-warning signal for the top ones.\n- Decide what would make you stop."),
# ---------------- EDUCATION ----------------
("Education","lesson-plan","Lesson Plan","Use when designing a lesson, course module, or workshop.",
 "- State the learning objective as something the learner can DO.\n- Sequence: hook, explain, model, practice, feedback, recap.\n- Build in active practice, not just exposition.\n- Add a quick check for understanding per section.\n- Note prerequisites and estimated time."),
("Education","explainer","Explainer","Use when explaining a concept clearly to a specific audience.",
 "- Anchor to what the audience already knows.\n- Give the one-sentence intuition first, then the detail.\n- Use one good analogy or worked example.\n- Address the usual misconception directly.\n- End with a check: can they explain it back?"),
("Education","quiz-builder","Quiz Builder","Use when creating a quiz or practice questions to test knowledge.",
 "- Map each question to a specific objective.\n- Write one unambiguous correct answer and plausible distractors.\n- Mix recall with application; avoid trick questions.\n- Add a short explanation for each answer.\n- Vary difficulty and keep wording clear."),
("Education","flashcards","Flashcards","Use when turning material into spaced-repetition flashcards.",
 "- One fact or idea per card; keep the front a precise prompt.\n- Prefer active recall over recognition.\n- Break compound facts into atomic cards.\n- Add a mnemonic or example on the back when helpful.\n- Tag by topic for review order."),
("Education","how-to-guide","How-To Guide","Use when writing step-by-step instructions for a task.",
 "- State the goal and prerequisites up front.\n- Number steps; one action per step; imperative voice.\n- Show expected output after key steps.\n- Call out common errors and how to recover.\n- End with how to verify success."),
("Education","concept-map","Concept Map","Use when mapping how ideas in a topic relate.",
 "- List the core concepts as nodes.\n- Connect them with labeled relationships (causes, part-of, contrasts).\n- Cluster by theme; keep the central idea central.\n- Prune weak links so structure stays readable.\n- Use it to find gaps in understanding."),
# ---------------- COMMUNICATION ----------------
("Communication","speech-writer","Speech Writer","Use when drafting a speech, talk, or spoken remarks.",
 "- Open with a hook; state the one message early.\n- Structure in three movements; signpost transitions.\n- Write for the ear: short sentences, concrete images, repetition.\n- Build to a clear call to action or close.\n- Mark pauses and emphasis; test by reading aloud."),
("Communication","presentation-coach","Presentation Coach","Use when preparing to deliver a presentation.",
 "- Lead with the takeaway; tell them what you'll prove.\n- One idea per slide; speak to it, don't read it.\n- Anticipate the top 3 questions and prepare answers.\n- Rehearse timing and the open/close verbatim.\n- Plan for the demo-fails and tech-fails case."),
("Communication","email-draft","Email Draft","Use when drafting an email, especially a sensitive or important one.",
 "- Name the goal and the one action you want from the reader.\n- Put the ask in the first two lines; keep it skimmable.\n- Match tone to the relationship; stay direct and warm.\n- Offer 2-3 strategic variants for hard sends (firm vs soft).\n- Add a subject that states the ask."),
("Communication","hard-conversation","Hard Conversation","Use when navigating a difficult or emotional conversation.",
 "- Separate the facts from the story and the feelings.\n- Lead with intent and shared goals, not blame.\n- Validate the other view before stating yours.\n- Ask open questions; listen for what's under the words.\n- Aim for a concrete next step, not a 'win'."),
("Communication","meeting-notes","Meeting Notes","Use when turning a meeting into useful notes and actions.",
 "- Capture decisions, owners, and due dates first.\n- Summarize discussion by topic, not chronologically.\n- Separate agreed actions from open questions.\n- Keep it skimmable; bold the decisions.\n- Send within the day while context is fresh."),
("Communication","storytelling","Storytelling","Use when you need a message to land through story, not just facts.",
 "- Find the one character and the one change.\n- Set stakes early; make the tension real.\n- Show, don't summarize, the turning point.\n- Tie the resolution to the point you're making.\n- Cut everything that doesn't serve the change."),
# ---------------- DEV / PROGRAMMING ----------------
("Development","debug","Debug","Use when tracking down a bug or unexpected behavior.",
 "- Reproduce reliably and shrink to the smallest failing case.\n- Form one hypothesis at a time; change one thing.\n- Read the actual error and the nearest state, not guesses.\n- Bisect (code, data, or history) to isolate the cause.\n- Fix the root, add a test that would have caught it."),
("Development","refactor","Refactor","Use when improving code structure without changing behavior.",
 "- Lock behavior behind tests before touching anything.\n- Make one structural change at a time; keep it green.\n- Name things for intent; remove duplication and dead code.\n- Reduce coupling; keep functions small and single-purpose.\n- Don't mix a refactor with a feature change."),
("Development","test-strategy","Test Strategy","Use when deciding what and how to test.",
 "- Push logic into fast unit tests; keep them deterministic.\n- Reserve integration tests for real boundaries.\n- Cover the risky and the irreversible first.\n- Test behavior, not implementation detail.\n- Add a regression test for every bug fixed."),
("Development","api-design","API Design","Use when designing an API or defining service boundaries.",
 "- Model resources and actions around the consumer's needs.\n- Be consistent: naming, errors, pagination, versioning.\n- Make the common case easy and the dangerous case explicit.\n- Return useful errors; never leak internals.\n- Document with real request/response examples."),
("Development","architecture-decision","Architecture Decision (ADR)","Use when making or recording a significant technical decision.",
 "- State the context and the forces in tension.\n- List the real options, not a straw man.\n- Compare on the few criteria that matter here.\n- Record the decision, the trade-offs, and the consequences.\n- Note what would make you revisit it."),
("Development","code-docs","Code Documentation","Use when documenting code, a module, or a library.",
 "- Document the why and the contract, not the obvious line.\n- Start each public unit with purpose, inputs, outputs, errors.\n- Add a runnable example for the main entry points.\n- Keep docs next to code so they stay in sync.\n- Note gotchas and invariants."),
("Development","commit-message","Commit Message","Use when writing a git commit message.",
 "- Subject: imperative, <=50 chars, what and why not how.\n- Blank line, then body explaining motivation and trade-offs.\n- Reference issues; call out breaking changes.\n- One logical change per commit.\n- Follow Conventional Commits if the repo does."),
("Development","pr-description","PR Description","Use when writing a pull request description.",
 "- Summarize what changes and why in two lines.\n- List the key changes and anything reviewers should focus on.\n- Note testing done and risks/rollback.\n- Link the issue; add screenshots for UI.\n- Keep it scannable; flag breaking changes."),
# ---------------- CYBERSECURITY ----------------
("Cybersecurity","threat-model","Threat Model","Use when threat-modeling a system or feature.",
 "- Diagram the system, data flows, and trust boundaries.\n- Enumerate threats with STRIDE per element.\n- Rate by likelihood and impact; focus on the top risks.\n- Map each to a mitigation or an accepted-risk note.\n- Revisit when the design or trust boundaries change."),
("Cybersecurity","detection-rules","Detection Rules","Use when writing Sigma or YARA detection rules from a described technique.",
 "- Describe the behavior and the observable artifacts.\n- Write the rule against stable fields, not brittle strings.\n- Reduce false positives with context conditions.\n- Map to MITRE ATT&CK; set severity.\n- Test against benign and malicious samples before shipping."),
("Cybersecurity","cve-writeup","CVE Write-up","Use when writing a vulnerability advisory or disclosure.",
 "- Summarize impact, affected versions, and prerequisites first.\n- Describe the root cause clearly; avoid a weaponized PoC.\n- Give a CVSS vector and a remediation/upgrade path.\n- Credit responsibly; follow coordinated disclosure.\n- Keep it factual; no exploitation guidance beyond what defenders need."),
("Cybersecurity","phishing-analysis","Phishing Analysis","Use when analyzing a suspicious link, email, or message.",
 "- Check sender, reply-to, and domain for look-alikes and punycode.\n- Expand shortened URLs; inspect the real destination, don't visit blindly.\n- Flag urgency, credential prompts, and mismatched links.\n- Rate the risk and explain the signals in plain language.\n- Advise: don't click, verify via a known channel, report."),
("Cybersecurity","hardening-audit","Hardening Audit","Use when auditing a host or service against security baselines.",
 "- Compare config against a known baseline (CIS-style).\n- Check accounts, services, patching, logging, and network exposure.\n- Flag defaults, weak crypto, and excess privilege.\n- Rank findings by risk; give the exact remediation.\n- Re-check after changes."),
("Cybersecurity","incident-response","Incident Response","Use during a security incident, to triage and coordinate.",
 "- Establish scope, severity, and an owner fast.\n- Contain before you clean; preserve evidence.\n- Communicate status on a cadence; log every action with a time.\n- Eradicate the root cause, then recover and verify.\n- Write a blameless postmortem with concrete follow-ups."),
("Cybersecurity","log-triage","Log Triage","Use when sifting logs for signs of compromise or a root cause.",
 "- Fix a timeline and the question you're answering.\n- Start from the alert/anomaly and pivot by host, user, and time.\n- Separate noise from signal with known-good baselines.\n- Correlate across sources; watch for gaps and cleared logs.\n- Record indicators and the narrative you can defend."),
# ---------------- SYSTEM / DEVICE ----------------
("System","disk-cleanup","Disk Cleanup","Use when freeing disk space or cleaning a device safely.",
 "- Measure first: find the largest files and folders.\n- Clear caches, temp, logs, and trash; empty build artifacts.\n- Remove orphaned packages and old snapshots.\n- Never delete system or user data without confirmation.\n- Report space reclaimed and what was removed."),
("System","system-update","System Update","Use when updating an operating system or its packages safely.",
 "- Back up or snapshot before major updates.\n- Refresh the package index, then review what will change.\n- Apply security updates first; reboot when required.\n- Hold or pin anything fragile; note kernel changes.\n- Verify services came back healthy afterward."),
("System","memory-optimize","Memory Optimize","Use when a machine is slow or low on memory.",
 "- Identify the top memory consumers before acting.\n- Close or restart leaking processes; cap runaway services.\n- Review startup/background apps and autoscaling limits.\n- Add swap only as a cushion, not a fix.\n- Re-measure; don't 'free RAM' with cargo-cult tools."),
("System","startup-audit","Startup Audit","Use when auditing what runs at boot or login.",
 "- List startup/login items and enabled services.\n- Identify each: needed, optional, or unknown.\n- Disable (don't delete) unknown or unneeded items.\n- Watch boot time and stability after changes.\n- Flag anything that looks like persistence malware."),
("System","backup-plan","Backup Plan","Use when setting up or reviewing backups.",
 "- Apply 3-2-1: three copies, two media, one offsite.\n- Automate and schedule; back up data, not just the system.\n- Encrypt backups; protect the keys separately.\n- TEST a restore - an untested backup is a hope.\n- Document what's covered and the recovery steps."),
("System","network-check","Network Check","Use when diagnosing connectivity or network performance.",
 "- Work up the stack: link, IP, DNS, route, service.\n- Test each hop; isolate local vs upstream.\n- Check DNS resolution and latency separately from throughput.\n- Watch for MTU, firewall, and captive-portal issues.\n- Record what works so you can bisect the break."),
# ---------------- REPORTS / DATA ----------------
("Reports","report-builder","Report Builder","Use when assembling a structured report or brief.",
 "- Open with the bottom line: findings and recommendation.\n- Then context, method, evidence, and caveats.\n- Use headings and small tables; one claim per paragraph.\n- Tie every recommendation to evidence.\n- Keep an appendix for detail; keep the body skimmable."),
("Reports","data-analysis","Data Analysis","Use when analyzing a dataset to answer a question.",
 "- State the question and the metric before touching data.\n- Profile the data: types, ranges, missing, outliers.\n- Compute in code, not in prose; show your steps.\n- Separate correlation from cause; quantify uncertainty.\n- Lead the write-up with the answer and one clear chart."),
("Reports","data-cleaning","Data Cleaning","Use when cleaning messy or inconsistent data.",
 "- Inspect before changing; log every transformation.\n- Standardize types, units, encodings, and date formats.\n- Handle missing values deliberately; don't silently drop.\n- Dedupe on a defined key; fix obvious errors, flag the rest.\n- Keep the raw file; write results to a new file."),
("Reports","dashboard-design","Dashboard Design","Use when designing a metrics dashboard.",
 "- Start from the decisions the dashboard should drive.\n- Put the most important metric top-left; group related panels.\n- Choose the right chart per question; avoid chart junk.\n- Show context (target, trend, comparison), not bare numbers.\n- Keep it legible in light and dark; label units."),
("Reports","kpi-tracker","KPI Tracker","Use when defining or tracking KPIs.",
 "- Pick few KPIs that map to real outcomes, not vanity.\n- Define each precisely: formula, source, owner, cadence.\n- Set a target and a threshold for action.\n- Track trend, not just the latest value.\n- Review and retire metrics that stop driving decisions."),
# ---------------- PRODUCTIVITY / POWER ----------------
("Productivity","workflow-automation","Workflow Automation","Use when automating a repetitive multi-step task.",
 "- Map the manual steps and the triggers between them.\n- Automate the boring, reversible parts first.\n- Keep a human checkpoint for risky or irreversible actions.\n- Make it idempotent and observable; log what it did.\n- Handle failure explicitly; never fail silently."),
("Productivity","prompt-optimizer","Prompt Optimizer","Use when improving a prompt to get better, more reliable output.",
 "- State the role, goal, and output format explicitly.\n- Give examples (positive and negative) and constraints.\n- Ask for step-by-step reasoning where it helps accuracy.\n- Specify length, tone, and the exact structure wanted.\n- Iterate: test, inspect failures, tighten the weak part."),
("Productivity","task-breakdown","Task Breakdown","Use when breaking a big goal into actionable tasks.",
 "- Clarify the done-state and constraints.\n- Decompose into tasks small enough to finish in one sitting.\n- Order by dependency; mark what's blocking.\n- Flag the risky unknowns to tackle first.\n- Keep owners and a next action on each."),
("Productivity","regex-builder","Regex Builder","Use when writing or debugging a regular expression.",
 "- Write down the exact strings to match and to reject.\n- Build incrementally; test against both sets at each step.\n- Prefer explicit character classes over broad wildcards.\n- Anchor and escape deliberately; watch catastrophic backtracking.\n- Comment the final pattern so the next reader survives."),
("Productivity","sql-optimize","SQL Optimize","Use when a query is slow or needs tuning.",
 "- Read the query plan; find the full scans and big sorts.\n- Index the columns in joins and filters; verify they're used.\n- Select only needed columns; push filters down early.\n- Avoid N+1 and correlated subqueries where a join works.\n- Re-measure on realistic data, not a tiny sample."),
("Productivity","cli-builder","CLI Builder","Use when designing a command-line tool's interface.",
 "- Design around verbs and clear subcommands.\n- Sensible defaults; make the common case one command.\n- Helpful --help, clear errors, and a non-zero exit on failure.\n- Read from stdin and write clean stdout for piping.\n- Keep output human-readable, with a --json mode for tooling."),
]

def main():
    SKILLS_DIR.mkdir(parents=True, exist_ok=True)
    by_cat = {}
    for cat, slug, title, desc, body in SKILLS:
        d = SKILLS_DIR / slug
        d.mkdir(parents=True, exist_ok=True)
        md = f"---\nname: {slug}\ndescription: {desc}\n---\n\n# {title}\n\n{body}\n"
        (d / "SKILL.md").write_text(md, encoding="utf-8")
        by_cat.setdefault(cat, []).append((slug, title, desc))

    # catalog
    lines = ["# ClaudeX skill catalog\n", f"Total skills: {len(SKILLS)}\n"]
    for cat in by_cat:
        lines.append(f"\n## {cat}\n")
        for slug, title, desc in by_cat[cat]:
            lines.append(f"- **{title}** (`{slug}`) - {desc}")
    (ROOT / "catalog.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"Generated {len(SKILLS)} skills across {len(by_cat)} categories.")
    for cat in by_cat:
        print(f"  {cat}: {len(by_cat[cat])}")

if __name__ == "__main__":
    main()
