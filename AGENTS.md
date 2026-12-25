# AGENTS.md

This file is for AI coding agents and maintainers working in this repository. Read it before editing, then read `README.md`, `_sidebar.md`, and any affected chapter files.

## Project

`cs-web-checklist` is a Docsify-style static revision website for Computer Science checklist content.

Repository root: the directory containing this `AGENTS.md` file. Do not rely on a machine-specific absolute path.

The site covers:

- IGCSE Computer Science 0478.
- AS Computer Science 9618.
- A2 Computer Science 9618.

## Stable Release And Audit Closure

**R7 is the stable release. The original audit and five follow-up reviews are closed. The project is in maintenance.**

- Annotated Git tag [`R7`](https://github.com/whuang0428/cs-web-checklist/tree/R7) (`refs/tags/R7`). Tag object `b0277d22f9a0910d1747217a2956cb105bdefe84`.
- Baseline commit `2efecedc8a4f58fb07b413a2270d2e72c4375729`, deployed by [Check site run 25](https://github.com/whuang0428/cs-web-checklist/actions/runs/51573782883).
- [GitHub Release and release notes](https://github.com/whuang0428/cs-web-checklist/releases/tag/R7) · [Live site](https://whuang0428.github.io/cs-web-checklist/).

R7 met the agreed exit criteria on 2026-12-24.

- All 20 in-scope items passed (10 P0, 7 P1, 3 P2). The seven outstanding findings were fixed and the other thirteen passed regression checks. No confirmed in-scope content, answer or marking error remained open.
- All 394 coverage entries were checked. The 12 original papers retained 75 marks each, with question and marking allocations verified.
- Automated checks, desktop and mobile navigation, search, answer disclosure and separate student and marking printouts passed.
- GitHub Actions and Pages deployment succeeded without warnings. The 91 published files matched the checked commit.

Item 16 remains a separate human trial, excluded from the 20 and from release blockers. Leave timing, difficulty, discrimination, A/B equivalence and marker agreement unverified until real trial evidence is available. Automated checks cannot close this item.

These results describe R7. Do not use the historical counts as permanent limits on future content or require a repeat of the full audit for routine changes.

## Maintenance And Review Scope

Default to a targeted review when any of the following occurs.

- Cambridge changes an applicable syllabus.
- A student or teacher reports a problem, or evidence points to a content, answer or marking error.
- A chapter, paper or major feature is added or changed.
- An automated check fails, the live site malfunctions, or a dependency causes a compatibility issue.

1. **Set the scope before reviewing.** Identify the trigger, affected material, expected behaviour and checks that will establish completion. Include related content and shared code when the evidence warrants it. Start a new project-wide audit only when the user explicitly requests one.
2. **Classify findings by evidence.** Reopen a closed item only when evidence shows its original acceptance criterion was missed or has regressed. Record the affected location, expected and observed results, and a reproducible example or authoritative source. Track a newly confirmed defect separately, even when it concerns the same topic.
3. **Keep optional improvements separate.** Put speculative edge cases, alternative wording, teaching refinements and extra test ideas in a short backlog for later prioritisation. They do not block closure. Treat a demonstrated wrong result, unfair marking or answer leak as a defect even if the trigger is rare.
4. **Verify and stop.** Fix confirmed defects within the task's scope when authorised. Run the required checks below and relevant regressions. Report any unresolved defect or unverified criterion explicitly. Once the agreed criteria pass and no confirmed in-scope defect remains, close the task. Do not add new acceptance criteria or start another review cycle automatically.

For an authorised release, verify the exact commit's Actions checks, warnings, Pages deployment and live content before declaring it published. Routine local maintenance does not require deployment.

## Safe Rollback To R7

**Reference only.** Obtain explicit authorisation for the rollback and its scope before changing anything. Explain the regression, which later changes would be lost and whether a smaller fix would suffice. Publishing a GitHub Release or checking out a tag does not change Pages. Preserve history, the R7 tag and the Release. Never reset shared history, force-push or replace the repository with a source archive.

### 1. Establish the recovery point

Confirm `origin` is `whuang0428/cs-web-checklist`. Run these read-only checks from the repository root. Stop on any failed command, missing reference or mismatch.

```bash
git status --short --branch
git ls-remote origin refs/heads/main refs/tags/R7 'refs/tags/R7^{}'
git rev-parse refs/tags/R7 'refs/tags/R7^{commit}'
gh release view R7 --repo whuang0428/cs-web-checklist --json tagName,url,isDraft,isPrerelease
```

- Compare the local and remote tag objects with the tag SHA above. Both the remote `^{}` line and local `^{commit}` must resolve to the baseline commit. Confirm the published, non-prerelease R7 URL above. Never move or recreate the tag to make a check pass.
- Record the remote `main` SHA, the active successful `github-pages` deployment SHA and run URL, affected URLs and observed behaviour. The deployed SHA may differ from `main`. Preserve all local work, including untracked files.

### 2. Prepare a reversible change

Start in a directory **outside** the working repository. Use a fresh clone and replace `INCIDENT` with a unique identifier. Run each step separately. Before branching, confirm a clean checkout, both R7 SHAs and a `base` matching the recorded remote tip.

```bash
git clone --branch main https://github.com/whuang0428/cs-web-checklist.git cs-r7-INCIDENT
cd cs-r7-INCIDENT
git status --short --branch
base=$(git rev-parse HEAD)
r7=$(git rev-parse 'refs/tags/R7^{commit}')
git rev-parse HEAD refs/tags/R7 'refs/tags/R7^{commit}'
git diff --name-status --find-renames "$base" "$r7"
git branch backup/pre-r7-INCIDENT "$base"
git switch -c rollback/r7-INCIDENT "$base"
```

Inspect `git diff "$base" "$r7" -- <paths>` for the approved files. Stop if the desired content is already present. Keep the backup branch until verification is complete. Preserve current `AGENTS.md`, `.github/`, deployment settings and unrelated fixes across all approaches. Obtain explicit approval for deletions before applying changes.

- For one isolated, non-merge regression, use `git revert --no-commit <bad-commit>` after reviewing its entire diff. On conflict, stop and inspect. Use `git revert --abort` only for an active conflicted revert in this isolated clone.
- For whole files, use `git restore --source="$r7" --staged --worktree -- <paths>`. Replace `<paths>` with individually reviewed file names. Restoring a tracked path absent from R7 can delete it. If later fixes share a file, use `git restore --patch --source="$r7" -- <paths>` and stage only the intended changes with `git add -p`.
- For a site-wide rollback, account for every changed, added, renamed and removed path, including linked assets. Restore only the approved list. Document intentional differences from R7.

### 3. Verify before publication

```bash
git status --short
git diff --cached --name-status
git diff --cached
git diff --cached --check
git diff --exit-code
python3 scripts/check_site.py
python3 scripts/test_check_site_negative.py
node --check assets/site.js
```

Require only approved staged changes and no unstaged or untracked files. For whole files restored from R7, `git diff --cached --exit-code "$r7" -- <paths>` must show no differences. Review partial fixes against the reported failure. Follow **Local Preview** and **Verification** below. Reproduce the original scenario and check course navigation, search, answer visibility, both print modes and mobile layout. Stop on failure.

### 4. Publish and verify the deployed result

1. Commit only the reviewed changes on the rollback branch. Record the incident, base SHA, candidate SHA and checks. Obtain explicit permission before pushing the branch, opening a PR or merging into `main`. Review the PR diff and require `site-check` to pass. If `main` advances, reassess from the new tip and retest before merging.
2. Record the resulting `main` SHA from the merged PR. In [Check site](https://github.com/whuang0428/cs-web-checklist/actions/workflows/check-site.yml), find the **push** run for that SHA. Only pushes to `main` deploy. Require successful `site-check` and `deploy` jobs, inspect annotations and logs for warnings or errors, and confirm the active Pages deployment matches that SHA.
3. In the isolated clone, run `git fetch --no-tags origin main`. Confirm `git rev-parse FETCH_HEAD` matches the deployed SHA and `git diff --exit-code HEAD FETCH_HEAD` shows the reviewed tree. Use the workflow's Pages export (currently `git archive FETCH_HEAD -- . ':(exclude).github'`). Compare the SHA-256 of each exported file with that of its decompressed HTTPS response. Require HTTP 200, check the home page and versioned CSS/JS URLs, and repeat with a fresh query string. Verify approved removals and repeat the affected browser checks on the live site.
4. Record the run, deployment, SHA, exceptions and test results. If checks fail or content differs, stop and report the mismatch. Before merge, leave the candidate unpublished. After merge, check which version is actually live. If reversal is needed, obtain approval for a new PR undoing the rollback against current `main`, preserve intervening changes and repeat verification.

## Stack

- Static HTML and Markdown.
- Docsify loaded from CDN in `index.html`.
- Docsify search plugin.
- Docsify pagination plugin.
- Mermaid and docsify-mermaid from CDN.
- Custom CSS in `assets/style.css`.

There is no npm package, build step, React app, or Vite config in this repository. Do not add one unless the user explicitly asks.

## Important Files

- `index.html`: Docsify runtime configuration and CDN scripts.
- `README.md`: concise no-script root fallback.
- `_coverpage.md`: cover-only course chooser.
- `_sidebar.md`: root course/shared-resource navigation.
- `ig-0478/README.md`, `as-9618/README.md`, `a2-9618/README.md`: course hubs.
- Each course folder's `_sidebar.md`: course-scoped navigation.
- `assets/style.css`: custom styling.
- `assets/site.js`: course identity, answer disclosure, table and pagination behaviour.
- `exam-technique.md`: exam technique and the stable Command Words anchor.
- `syllabus-versions.md`: active syllabus-cycle record.
- `coverage.md`: maintainer-only inventory; exclude it from student navigation/search.
- `ig-0478/chapter-*.md`: IGCSE 0478 chapters.
- `ig-0478/paper-1-review*.md`: two independent original 75-mark IGCSE Paper 1 reviews.
- `ig-0478/paper-2-review*.md`: two original 75-mark IGCSE Paper 2 mixed reviews.
- `as-9618/chapter-*.md`: AS 9618 chapters.
- `as-9618/paper-1-review*.md`: two independent original 75-mark AS Paper 1 reviews.
- `as-9618/paper-2-review*.md`: two original 75-mark AS 9618 Paper 2 mixed reviews.
- `a2-9618/chapter-*.md`: A2 9618 chapters.
- `a2-9618/paper-3-review*.md`: two original 75-mark A2 9618 Advanced Theory reviews.
- `a2-9618/paper-4-review*.md`: two original 75-mark A2 9618 Java practical reviews.

Do not edit `.git`, generated browser caches, or temporary files.

## Local Preview

Because Docsify fetches Markdown files, prefer serving the folder over opening `index.html` directly:

```bash
python3 -m http.server 8000
```

Then open:

```text
http://127.0.0.1:8000/
```

If another server already uses port 8000, choose a different port.

## Content Structure

Current course hubs and sidebars:

- `IGCSE 0478`
  - `ig-0478/chapter-1.md` through `chapter-10.md`
  - `ig-0478/paper-1-review.md`
  - `ig-0478/paper-1-review-2.md`
  - `ig-0478/paper-2-review.md`
  - `ig-0478/paper-2-review-2.md`
- `AS 9618`
  - `as-9618/chapter-1.md` through `chapter-12.md`
  - `as-9618/paper-1-review.md`
  - `as-9618/paper-1-review-2.md`
  - `as-9618/paper-2-review.md`
  - `as-9618/paper-2-review-2.md`
- `A2 9618`
  - `a2-9618/chapter-13.md` through `chapter-20.md`
  - `a2-9618/paper-3-review.md`
  - `a2-9618/paper-3-review-2.md`
  - `a2-9618/paper-4-review.md`
  - `a2-9618/paper-4-review-2.md`

When adding or renaming pages, update the relevant course hub/sidebar and the explicit search paths in `index.html`. Keep the root navigation at course level.

## Maturity And Improvement Priorities

This repository is a revision checklist and marked-practice hub. It should not be presented as a full textbook, full lesson sequence or complete past-paper archive.

Already addressed in the current baseline:

- The root page is a cover-only course chooser; three course hubs and course-specific sidebars separate the levels.
- `coverage.md` is maintainer-only; `exam-technique.md` and `syllabus-versions.md` are shared student resources.
- A dependency-free structural checker and GitHub Actions workflow validate chapter inventory, editorial contracts, versions, headings, links, scoped navigation, explicit search paths, practice totals, A/B independence, runtime hooks and pinned CDN versions.
- Student-facing chapter headings use syllabus-aligned wording instead of `Trend-Based` or `Past Paper Focus` entry titles.
- Teacher-only sections have been removed from student-facing pages.
- All 30 chapters use the shared editorial contract and course/Paper/version metadata.
- IGCSE 0478 checklist coverage includes Chapters 1-10 and two independent 75-mark Paper 1 sets.
- IGCSE Chapters 7-10 include syllabus maps, worked examples, 10-mark checks, 20-mark practice and full answers.
- Two original 75-mark IGCSE Paper 2 mixed reviews and mark schemes cover Topics 7-10.
- AS 9618 checklist coverage includes Chapters 1-12 and two independent 75-mark Paper 1 sets.
- AS Chapters 9-12 include syllabus maps, worked examples, 10-mark checks, 20-mark practice and full answers.
- Two original 75-mark AS Paper 2 mixed reviews and mark schemes cover Sections 9-12.
- A2 9618 checklist coverage now includes Chapters 13-20.
- A2 Chapters 19-20 include syllabus maps, executable Java examples, pseudocode planning, worked examples, 10-mark checks and 20-mark practice.
- Two independent original 75-mark A2 Paper 3 reviews cover Sections 13-20.
- Two original 75-mark A2 Paper 4 Java practicals and reference mark schemes cover Sections 19-20.

Ongoing maintenance priorities:

1. Keep all practice sets independent and avoid duplicating scenarios merely to increase page count.
2. Keep practical Java examples executable and preserve pseudocode across all three course levels.
3. Maintain keyboard, contrast, mobile and long-code-block accessibility.
4. Keep recent-paper references as supporting evidence, but do not make them the main page title or site positioning.
5. Do not add teacher notes, teaching guides, classroom-management advice, or teacher-only appendices to public pages.

## Content Style

Write for students revising Computer Science.

Good checklist pages should be:

- syllabus-aligned
- concise but complete enough for revision
- organized with clear headings
- focused on mark-scheme language and common mistakes
- written in original wording
- suitable for quick scanning before practice questions

Use tables, bullet lists, short explanations, and examples where they improve revision value.

Do not copy official exam questions, markschemes, textbook pages, screenshots, or long official text. You may align structure and emphasis with official syllabuses, but public content must be original.

## Markdown And Docsify Rules

- Keep heading levels consistent; each chapter should have one clear `#` title.
- Use relative links that work from Docsify routes.
- Avoid raw HTML inside chapter pages unless existing styling or layout needs it.
- Mermaid diagrams are allowed if they render clearly in Docsify.
- If Mermaid syntax is added, verify the diagram renders in the browser.
- Keep `_sidebar.md` simple and readable.

## Verification

Run the dependency-free structural checks for every change:

```bash
python3 scripts/check_site.py
```

For maintainer-only instructions such as `AGENTS.md`, run the structural check and `git diff --check`. Browser checks apply when student-facing content or site behaviour changes.

For Markdown edits rendered by the site:

```bash
python3 -m http.server 8000
```

Then manually check:

- Home page loads.
- Sidebar loads.
- Search box works.
- Edited chapter route opens.
- Previous/next pagination still works.
- Mermaid diagrams render if touched.
- Mobile width does not cause table or code overflow.

For CSS or `index.html` changes, check multiple course pages and mobile width.

## Working Rules

- Check `git status --short` before editing.
- Preserve user changes and do not revert unrelated work.
- Keep this repository simple; prefer Markdown/CSS/Docsify changes over new tooling.
- Do not introduce package managers, generated build output, or framework migrations unless explicitly requested.
- Do not push, publish, or deploy unless the user explicitly asks.
