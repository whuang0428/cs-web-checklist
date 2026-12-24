#!/usr/bin/env python3
"""Mutation tests for the structural checker.

All mutations run in a temporary repository copy. Rejection controls must fail
for the expected reason. Valid paraphrases and reuse warnings are checked
separately. Structural evidence alone cannot establish teaching accuracy.
"""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
from collections.abc import Callable
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def write_text(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8")


def mutate_delete_objective(root: Path) -> None:
    path = root / "coverage.md"
    lines = path.read_text(encoding="utf-8").splitlines()
    write_text(path, "\n".join(line for line in lines if not line.startswith("| IG-1.1-01 |")) + "\n")


def mutate_duplicate_objective(root: Path) -> None:
    path = root / "coverage.md"
    text = path.read_text(encoding="utf-8")
    row = next(line for line in text.splitlines() if line.startswith("| IG-1.1-01 |"))
    write_text(path, text + "\n" + row + "\n")


def mutate_unknown_objective(root: Path) -> None:
    path = root / "coverage.md"
    text = path.read_text(encoding="utf-8")
    write_text(path, text.replace("| IG-1.1-01 |", "| IG-1.1-99 |", 1))


def mutate_invalid_status(root: Path) -> None:
    path = root / "coverage.md"
    lines = path.read_text(encoding="utf-8").splitlines()
    for index, line in enumerate(lines):
        if line.startswith("| IG-1.1-01 |"):
            lines[index] = line.removesuffix(" covered |") + " partial |"
            break
    write_text(path, "\n".join(lines) + "\n")


def replace_once(relative_path: str, original: str, replacement: str) -> Callable[[Path], None]:
    def mutate(root: Path) -> None:
        path = root / relative_path
        text = path.read_text(encoding="utf-8")
        if original not in text:
            raise RuntimeError(f"control text missing from {relative_path}: {original}")
        write_text(path, text.replace(original, replacement, 1))
    return mutate


def mutate_remove_answer(root: Path) -> None:
    path = root / "coverage.md"
    lines = path.read_text(encoding="utf-8").splitlines()
    for index, line in enumerate(lines):
        if line.startswith("| IG-1.1-01 |"):
            answer = "; [answers](ig-0478/chapter-1.md#quick-check-answers) — QC1"
            lines[index] = line.replace(answer, "", 1)
            break
    write_text(path, "\n".join(lines) + "\n")


def mutate_collapse_reviewed_scope(root: Path) -> None:
    path = root / "coverage.md"
    lines = path.read_text(encoding="utf-8").splitlines()
    for index, line in enumerate(lines):
        if line.startswith("| AS-2.1-14 |"):
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            cells[1] = "explain IP addressing"
            lines[index] = "| " + " | ".join(cells) + " |"
            break
    write_text(path, "\n".join(lines) + "\n")


def mutate_collapse_atomic_matrix(root: Path) -> None:
    path = root / "coverage.md"
    lines = path.read_text(encoding="utf-8").splitlines()
    for index, line in enumerate(lines):
        if line.startswith("| IG-10-03a |"):
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            cells[1] = "convert logic representations"
            lines[index] = "| " + " | ".join(cells) + " |"
            break
    write_text(path, "\n".join(lines) + "\n")


def mutate_collapse_algorithm_scope(root: Path) -> None:
    path = root / "coverage.md"
    lines = path.read_text(encoding="utf-8").splitlines()
    for index, line in enumerate(lines):
        if line.startswith("| IG-7-05a |"):
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            cells[1] = "apply validation"
            lines[index] = "| " + " | ".join(cells) + " |"
            break
    write_text(path, "\n".join(lines) + "\n")


def mutate_remove_storage_example(root: Path) -> None:
    path = root / "coverage.md"
    lines = path.read_text(encoding="utf-8").splitlines()
    for index, line in enumerate(lines):
        if line.startswith("| IG-3.3-03 |"):
            lines[index] = line.replace(", SD card", "", 1)
            break
    write_text(path, "\n".join(lines) + "\n")


def mutate_remove_targeted_answer(root: Path) -> None:
    path = root / "coverage.md"
    lines = path.read_text(encoding="utf-8").splitlines()
    for index, line in enumerate(lines):
        if line.startswith("| IG-7-02a |"):
            answer = "; [answers](ig-0478/chapter-7.md#targeted-syllabus-drill-answers) — TD2(a)"
            lines[index] = line.replace(answer, "", 1)
            break
    write_text(path, "\n".join(lines) + "\n")


def mutate_markdown_fence(root: Path) -> None:
    path = root / "a2-9618" / "chapter-19.md"
    write_text(path, path.read_text(encoding="utf-8") + "\n```\n")


def mutate_answer_part(root: Path) -> None:
    path = root / "ig-0478" / "paper-2-review.md"
    text = path.read_text(encoding="utf-8")
    original = "### Question 6 Indicative Marking Points [8]\n\n1."
    assert original in text
    write_text(path, text.replace(original, "### Question 6 Indicative Marking Points [8]\n\n2.", 1))


def mutate_drill_total(root: Path) -> None:
    path = root / "ig-0478" / "chapter-7.md"
    text = path.read_text(encoding="utf-8")
    assert "**Total: 40 marks**" in text
    write_text(path, text.replace("**Total: 40 marks**", "**Total: 28 marks**", 1))


def mutate_python_behaviour(root: Path) -> None:
    path = root / "ig-0478" / "chapter-8.md"
    text = path.read_text(encoding="utf-8")
    assert "0 <= mark <= 100" in text
    write_text(path, text.replace("0 <= mark <= 100", "0 < mark < 100", 1))


def mutate_as_java_behaviour(root: Path) -> None:
    path = root / "as-9618" / "chapter-11.md"
    text = path.read_text(encoding="utf-8")
    assert "statistics.total += mark;" in text
    write_text(path, text.replace("statistics.total += mark;", "statistics.total = mark;", 1))


def mutate_relative_links(root: Path) -> None:
    path = root / "index.html"
    text = path.read_text(encoding="utf-8")
    assert "relativePath: true" in text
    write_text(path, text.replace("relativePath: true", "relativePath: false", 1))


def mutate_duplicate_source_id(root: Path) -> None:
    path = root / "audit" / "source-manifest.csv"
    lines = path.read_text(encoding="utf-8").splitlines()
    write_text(path, "\n".join(lines + [lines[1]]) + "\n")


def mutate_invalid_source_hash(root: Path) -> None:
    path = root / "audit" / "source-manifest.csv"
    text = path.read_text(encoding="utf-8")
    original = "e89c9629185d75b7e182e74460f1b0fd62e30c71f2ae4d67c9563123ca0558d1"
    assert original in text
    write_text(path, text.replace(original, "not-a-sha256", 1))


def mutate_missing_registered_source(root: Path) -> None:
    path = root / "audit" / "source-manifest.csv"
    lines = path.read_text(encoding="utf-8").splitlines()
    write_text(path, "\n".join(line for line in lines if not line.startswith("9618-MS-41-MJ24,")) + "\n")


def mutate_unsupported_source_phrase(root: Path) -> None:
    path = root / "ig-0478" / "chapter-1.md"
    write_text(path, path.read_text(encoding="utf-8") + "\nCambridge accepts any equivalent wording.\n")


def mutate_unregistered_official_label(root: Path) -> None:
    path = root / "ig-0478" / "chapter-1.md"
    write_text(path, path.read_text(encoding="utf-8") + "\n## MS-aligned answer\n")


def mutate_subject_version(root: Path) -> None:
    path = root / "ig-0478" / "chapter-1.md"
    text = path.read_text(encoding="utf-8")
    assert "0478 · 2026–2028 · Version 6" in text
    write_text(path, text.replace("0478 · 2026–2028 · Version 6", "0478 · 2026–2028 · Version 5", 1))


def mutate_round_arity(root: Path) -> None:
    path = root / "ig-0478" / "chapter-8.md"
    text = path.read_text(encoding="utf-8")
    assert "ROUND(Total / Count, 2)" in text
    write_text(path, text.replace("ROUND(Total / Count, 2)", "ROUND(Total / Count)", 1))


def mutate_9618_random_name(root: Path) -> None:
    path = root / "as-9618" / "chapter-1.md"
    write_text(path, path.read_text(encoding="utf-8") + "\nUse `RANDOM()` to obtain a random value.\n")


def mutate_ig_language_scope(root: Path) -> None:
    path = root / "ig-0478" / "paper-2-review.md"
    text = path.read_text(encoding="utf-8")
    original = "Use pseudocode, Python, Visual Basic or Java."
    assert original in text
    write_text(path, text.replace(original, "Use pseudocode or Python.", 1))


def mutate_missing_semantic_audit_row(root: Path) -> None:
    path = root / "audit" / "stage7-a2-semantic-audit.csv"
    lines = path.read_text(encoding="utf-8").splitlines()
    write_text(path, "\n".join(line for line in lines if not line.startswith("A2-13.1-01,")) + "\n")


def mutate_unverified_semantic_audit(root: Path) -> None:
    path = root / "audit" / "stage7-a2-semantic-audit.csv"
    text = path.read_text(encoding="utf-8")
    original = "A2-13.1-01,verified,verified,"
    assert original in text
    write_text(path, text.replace(original, "A2-13.1-01,verified,partial,", 1))


def mutate_unknown_audit_source(root: Path) -> None:
    path = root / "audit" / "stage7-a2-semantic-audit.csv"
    text = path.read_text(encoding="utf-8")
    original = "9618-SYL-2027-2029-V3"
    assert original in text
    write_text(path, text.replace(original, "9618-SYL-UNKNOWN", 1))


def mutate_focus_colour(root: Path) -> None:
    path = root / "assets" / "style.css"
    text = path.read_text(encoding="utf-8")
    write_text(path, text.replace("--focus: #b45309", "--focus: #f59e0b", 1))


def mutate_practical_tests(root: Path) -> None:
    path = root / "a2-9618" / "paper-4-review.md"
    text = path.read_text(encoding="utf-8")
    write_text(path, text.replace('check("A1.4 ', 'check("A1.3 ', 1))


def mutate_race_time(root: Path) -> None:
    path = root / "a2-9618" / "paper-4-review-2.md"
    text = path.read_text(encoding="utf-8")
    write_text(path, text.replace("!Double.isFinite(finishTime) || ", "", 1))


def mutate_answer_heading(root: Path) -> None:
    path = root / "assets" / "site.js"
    text = path.read_text(encoding="utf-8")
    write_text(path, text.replace("text.indexOf('indicative marking points')", "text.indexOf('mark scheme')", 1))


def mutate_student_print(root: Path) -> None:
    path = root / "assets" / "style.css"
    text = path.read_text(encoding="utf-8")
    write_text(path, text.replace(".markdown-section:not(.print-with-answers) .answer-disclosure",
                                  ".answer-disclosure:not([open])", 1))


def mutate_count_output(root: Path) -> None:
    path = root / "as-9618" / "paper-2-review-2.md"
    text = path.read_text(encoding="utf-8")
    write_text(path, text.replace("Output the count in both cases", "Use the count in both cases", 1))


def mutate_readfile_type(root: Path) -> None:
    path = root / "a2-9618" / "chapter-13.md"
    text = path.read_text(encoding="utf-8")
    write_text(path, text.replace('READFILE "Keys.txt", Line', 'READFILE "Keys.txt", Key', 1))


def replace_dictionary_explanation(root: Path, replacement: str = "A dictionary is covered here.") -> None:
    path = root / "a2-9618" / "chapter-19.md"
    text = path.read_text(encoding="utf-8")
    original = (
        "A dictionary stores **key–value pairs** and supports `insert(key, value)`, "
        "`find(key)` and `delete(key)`. Keys are unique even when values repeat. "
        "It may be represented by parallel key/value arrays, a binary search tree, "
        "or a hash table. With open-address hashing, insertion and search must use "
        "the same probe sequence; deletion uses a tombstone rather than an empty "
        "slot so later colliding keys remain reachable."
    )
    if original not in text:
        raise RuntimeError("semantic control source paragraph was not found")
    write_text(path, text.replace(original, replacement, 1))


def run_checker(root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "scripts/check_site.py"],
        cwd=root,
        text=True,
        capture_output=True,
        check=False,
    )


def swap_sources(root: Path) -> None:
    path = root / "ig-0478/chapter-1.md"
    text = path.read_text(encoding="utf-8")
    links = list(re.finditer(r"\[[^\]\n]*Q\d[^\]\n]*\]\(https://[^)\n]*_ms_[^)]*\)", text))
    first = links[0]
    second = next(m for m in links if "\n### " in text[first.end():m.start()] and m[0] != first[0])
    write_text(path, text[:first.start()] + second[0] + text[first.end():second.start()]
               + first[0] + text[second.end():])


def check_reuse_warnings(root: Path, failures: list[str]) -> None:
    # Recreate the old pair on both sides. Neither current paper needs to keep it.
    a = root / "as-9618/paper-2-review.md"
    source = a.read_text(encoding="utf-8")
    pos = source.index("2. The replacement is a stub")
    sample = ("2. White-box; integration; acceptance. **[3]**\n"
              "3. Corrective for a fault **[1]**. Adaptive for a change **[1]**. **[2]**")
    path = root / "as-9618/paper-2-review-2.md"
    original = path.read_text(encoding="utf-8")
    start = original.index("2. The strict comparison incorrectly")
    end = original.index("\n\n", start)
    for label, answers, expect_warning in (
        ("same ordered answers", "White-box; integration; acceptance", True),
        ("same answers, comma separated", "White-box, integration, acceptance", True),
        ("shared terms in another order", "Acceptance; integration; white-box", False),
    ):
        replacement = (f"2. {answers}. **[3]**\n"
                       "3. Dosage fault: corrective **[1]**; new OS: adaptive **[1]**. **[2]**")
        try:
            write_text(a, source[:pos] + sample + source[source.index("\n\n", pos):])
            write_text(path, original[:start] + replacement + original[end:])
            result = run_checker(root)
        finally:
            write_text(a, source)
            write_text(path, original)
        warning = "Manual review: repeated ordered answers (5 marks)" in result.stdout
        if result.returncode or warning != expect_warning:
            failures.append(f"{label}: exit {result.returncode}, warning {warning}")
        else:
            print(f"PASS (accepted, warning={warning}): {label}")

    # Remove the cross-record state to recreate the chapter's worked example.
    copied = (source.replace("   DECLARE Previous : STRING\n", "", 1)
              .replace('   Previous <- ""\n', "", 1)
              .replace(" AND DataLine <> Previous", "", 1)
              .replace("           Previous <- DataLine\n", "", 1))
    try:
        write_text(a, copied)
        result = run_checker(root)
    finally:
        write_text(a, source)
    if result.returncode or "Manual review: worked example reused: as-9618/chapter-10.md" not in result.stdout:
        failures.append("missed the renamed worked example in AS Paper 2")
    else:
        print("PASS (accepted, warning=True): renamed worked example")

    # Place a renamed paper solution inside a valid drill answer without
    # changing its surrounding headings or the question's declared marks.
    chapter = root / "a2-9618/chapter-19.md"
    original = chapter.read_text(encoding="utf-8")
    paper = (root / "a2-9618/paper-3-review-2.md").read_text(encoding="utf-8")
    solution = paper.split("### Question 7 Indicative Marking Points", 1)[1].split("```text", 1)[1].split("```", 1)[0]
    title = "### Algorithm Construction Drill Answers"
    try:
        renamed = solution.replace("Head", "Start").replace("Current, Previous,", "Previous, Current,")
        insert = title + "\n\n```text" + renamed + "```"
        write_text(chapter, original.replace(title, insert, 1))
        result = run_checker(root)
    finally:
        write_text(chapter, original)
    if result.returncode or "Manual review: worked example reused: a2-9618/chapter-19.md" not in result.stdout:
        failures.append("missed renamed drill answer in Paper 3")
    else:
        print("PASS (accepted, warning=True): renamed drill solution")

    # Neither short inline rules nor a nested ADT spans a complete program.
    chapter = root / "a2-9618/chapter-20.md"
    paper = root / "a2-9618/paper-3-review.md"
    practical = root / "a2-9618/paper-4-review.md"
    originals = {p: p.read_text(encoding="utf-8") for p in (chapter, paper, practical)}
    part = re.search(r"^    static class HashTable \{.*?^    \}", originals[chapter], re.M | re.S)
    if not part:
        raise RuntimeError("missing chapter dictionary for reuse check")
    try:
        write_text(paper, originals[paper].replace("### Question 8 Indicative Marking Points [9]",
            "### Question 8 Indicative Marking Points [9]\n\n"
            "`FACT checked(\"A1\")`. `RULE ready(P) IF checked(P)`. `GOAL ready(\"A1\")`.", 1))
        write_text(practical, originals[practical].replace("class Paper4AQuestion3 {",
            "class Paper4AQuestion3 {\n" + part[0].replace("HashTable", "Lookup"), 1))
        result = run_checker(root)
    finally:
        for path, content in originals.items():
            write_text(path, content)
    for kind in ("declarative example", "nested Java class"):
        if result.returncode or f"Manual review: {kind} reused:" not in result.stdout:
            failures.append(f"missed renamed {kind} in exam answer")
        else:
            print(f"PASS (accepted, warning=True): renamed {kind}")


def main() -> int:
    chapter = "ig-0478/chapter-1.md"
    heading = "#### Question 1 Indicative Marking Points"
    manifest = "audit/source-manifest.csv"

    def weaken_gate_sample(root: Path) -> None:
        # Both tables still agree on W, but the old bypass now earns full marks.
        paper = "ig-0478/paper-2-review-2.md"
        replace_once(paper, "| 1 | 1 | 1 | |", "| 1 | 1 | 0 | |")(root)
        replace_once(paper, "| 1 | 1 | 1 | 0 |", "| 1 | 1 | 0 | 0 |")(root)

    rejected_controls: list[tuple[str, str, Callable[[Path], None], str]] = [
        ("wrong 16-bit result", chapter, replace_once(
            chapter, "1000000000000011 = 32771", "1000000000000011 = 32770"), "incorrect 16-bit conversion"),
        ("wrong Pages step ID", ".github/workflows/check-site.yml", replace_once(
            ".github/workflows/check-site.yml", "steps.upload.outputs.artifact_id", "steps.bundle.outputs.artifact_id"),
         "Pages artifact ID must come from the upload step"),
        ("missing print fallback", "index.html", replace_once(
            "index.html", "article#main:not(.print-with-answers)", "article#main.print-with-answers"),
         "independent student print protection"),
        ("clipped code without stylesheet", "index.html", replace_once(
            "index.html", "white-space: pre-wrap", "white-space: pre"),
         "independent print wrapping for code"),
        ("fallback exposes raw solutions", "index.html", replace_once(
            "index.html", "return '<p role=\"alert\">", "return html;\n          return '<p role=\"alert\">"),
         "missing script fallback"),
        ("paper-specific bypass", "assets/site.js", replace_once(
            "assets/site.js", "function foldAnswers(section) {",
            "function foldAnswers(section) {\n    if (location.hash.includes('paper-')) return;"),
         "paper solution not folded"),
        ("overwritten caption", "assets/site.js", replace_once(
            "assets/site.js", "details.appendChild(summary);",
            "summary.textContent = heading.nextElementSibling.textContent;\n      details.appendChild(summary);"),
         "answer in closed caption"),
        ("answer mode restored after cancellation", "assets/site.js", replace_once(
            "assets/site.js", "section.classList.remove('print-with-answers');",
            "section.classList.remove('print-with-answers');\n          section.classList.add('print-with-answers');"),
         "print state survives cancellation"),
        ("open attribute overrides print isolation", "assets/style.css", replace_once(
            "assets/style.css", "  .answer-disclosure { border: 0;",
            "  article#main > [open] { display: block !important; }\n  .answer-disclosure { border: 0;"),
         "conflicting student print"),
        ("drawer left open at 320", "assets/site.js", replace_once(
            "assets/site.js", "narrowScreen.matches && event.target.closest(",
            "narrowScreen.matches && innerWidth > 320 && event.target.closest("),
         "drawer covers content at 320px"),
        ("focus goes to page title", "assets/site.js", replace_once(
            "assets/site.js", "revealContentAnchor(id, true);",
            "revealContentAnchor(document.querySelector('article h1').id, true);"),
         "focus missed selected search result"),
        ("zero count omitted", "as-9618/paper-2-review-2.md", replace_once(
            "as-9618/paper-2-review-2.md", "OUTPUT count\nIF count is greater than zero",
            "IF count is greater than zero\n    OUTPUT count"), "temperature example must output count"),
        ("inclusive endpoints lost", "as-9618/paper-2-review-2.md", replace_once(
            "as-9618/paper-2-review-2.md", "-30.0 to 50.0 inclusive", "-30.0 to 50.0 exclusive"),
         "temperature example must include both endpoints"),
        ("wrong NOT A diagnostic", "ig-0478/paper-2-review-2.md", replace_once(
            "ig-0478/paper-2-review-2.md", "`ABC = 000` gives `W = 1`", "`ABC = 000` gives `W = 0`"),
         "missing unmarked NOT A diagnostic"),
        ("solution in disclosure caption", chapter, replace_once(
            chapter, heading, heading + " — 11001011"), "unexpected text in answer heading"),
        ("solution after mark allocation", "as-9618/chapter-5.md", replace_once(
            "as-9618/chapter-5.md", "OS purpose **[3]** :id=", "OS purpose **[3]** allocates processor time :id="),
         "possible result in answer title"),
        ("grouping only after sidebar fetch", "assets/site.js", replace_once(
            "assets/site.js", "hook.afterEach(function (html)", "hook.doneEach(function (html)"),
         "missing foldAnswers call"),
        ("ungrouped HTML after failure", "assets/site.js", replace_once(
            "assets/site.js", "return template.innerHTML;", "return html;"), "unsafe fallback"),
        ("unfiltered summary", "assets/site.js", replace_once(
            "assets/site.js", "summary.textContent = answerCaption(heading)", "summary.textContent = heading.textContent"),
         "missing answer caption protection"),
        ("desktop search disabled", "assets/site.js", replace_once(
            "assets/site.js", "if (!link || event.button !== 0", "if (!link || !narrowScreen.matches || event.button !== 0"),
         "search selection must work on both layouts"),
        ("no cross-page protection", "assets/site.js", replace_once(
            "assets/site.js", ": inIndexedAnswer(href)", ": false"), "missing cross-page answer classification"),
        ("print state survives cancellation", "assets/site.js", replace_once(
            "assets/site.js", "section.classList.remove('print-with-answers');", "section.classList.add('print-with-answers');"),
         "missing print mode reset"),
        ("print override via native open attribute", "assets/style.css", replace_once(
            "assets/style.css", "  .answer-disclosure { border: 0;",
            "  article#main details[open] { display: block !important; }\n  .answer-disclosure { border: 0;"),
         "conflicting student print"),
        ("drawer fails to dismiss on Tab", "assets/site.js", replace_once(
            "assets/site.js", "document.addEventListener('focusin'", "document.addEventListener('mouseup'"),
         "mobile drawer must close"),
        ("sidebar hidden only on wide displays", "assets/style.css", replace_once(
            "assets/style.css", "@media screen and (min-width: 769px)", "@media screen and (min-width: 1500px)"),
         "closed desktop sidebar"),
        ("wrong temperature output", "as-9618/paper-2-review-2.md", replace_once(
            "as-9618/paper-2-review-2.md", "OUTPUT count\n", "OUTPUT total\n"),
         "temperature example must output count"),
        ("question and answer inputs differ", "ig-0478/paper-2-review-2.md", replace_once(
            "ig-0478/paper-2-review-2.md", "| 1 | 1 | 1 | |", "| 1 | 1 | 0 | |"),
         "warning circuit needs four distinct inputs and matching answers"),
        ("gate bypass scores full marks", "ig-0478/paper-2-review-2.md", weaken_gate_sample,
         "warning circuit cannot distinguish"),
        ("K-map benefit omitted", "coverage.md", replace_once(
            "coverage.md", "benefits of using K-maps", "benefits of a simpler circuit"),
         "A2-15.2-04 omits reviewed"),
        ("Setext interruption in marking points", chapter, replace_once(
            chapter, "(b) `E5` [1]", "Conversion results\n------------------\n\n(b) `E5` [1]"),
         "answer interrupted by Conversion results"),
        ("numeric result in answer title", chapter, replace_once(
            chapter, "2. `1000000000000011 = 32771",
            "#### Answer (a) Decimal result 32771\n\n2. `1000000000000011 = 32771"),
         "possible result in answer title"),
        ("unsafe search title", "assets/site.js", replace_once(
            "assets/site.js", "part ? part[0] : 'Answer'", "title.innerText"),
         "missing search answer title protection"),
        ("desktop sidebar still tabbable", "assets/style.css", replace_once(
            "assets/style.css", "body.close .sidebar { visibility: hidden;", "body.close .sidebar { visibility: visible;"),
         "closed desktop sidebar"),
        ("print button mix-up", "assets/site.js", replace_once(
            "assets/site.js", "function () { window.print(); }", "function () { answers.click(); }"),
         "student button must use ordinary printing"),
        ("qualified print override", "assets/style.css", replace_once(
            "assets/style.css", "  .answer-disclosure { border: 0;",
            "  article.markdown-section:not(.print-with-answers) details.answer-disclosure[open] "
            "{ display: block !important; }\n  .answer-disclosure { border: 0;"),
         "conflicting student print"),
        ("removed software interrupt example", "coverage.md", replace_once(
            "coverage.md", "; [quick check](ig-0478/chapter-4.md#_10-mark-quick-check) — QC6; "
            "[answers](ig-0478/chapter-4.md#quick-check-answers) — QC6", ""), "missing reviewed task"),
        ("removed batch deletion trace", "coverage.md", replace_once(
            "coverage.md", "; [A2 Paper 3 Set B](a2-9618/paper-3-review-2.md#question-7-choosing-algorithms-9) — Q7.1–2; "
            "[answers](a2-9618/paper-3-review-2.md#question-7-indicative-marking-points-9) — Q7.1–2", ""),
         "missing reviewed task"),
        ("non-rendered cover in search", "index.html", replace_once(
            "index.html", "paths: [", "paths: ['/',"), "exclude the cover"),
        ("automatic root result", "assets/site.js", replace_once(
            "assets/site.js", "result.remove();", "return;"), "missing search filter"),
        ("legacy anchor replacing search prompt", "assets/site.js", replace_once(
            "assets/site.js", "if (prompt) {", "if (prompt && !rawText.trim()) {"), "missing search prompt"),
        ("answer label missing from subpart", "as-9618/chapter-5.md", replace_once(
            "as-9618/chapter-5.md", "#### Answer (a) OS purpose", "#### (a) OS purpose"),
         "searchable answer subheading"),
        ("answer excerpts visible", "assets/site.js", replace_once(
            "assets/site.js", "if (answer || subpart)", "if (subpart)"), "missing search answer redaction"),
        ("inverted disclosure guard", "assets/site.js", replace_once(
            "assets/site.js", "if (!isAnswerHeading(heading) ||", "if (isAnswerHeading(heading) ||"),
         "incorrect disclosure guard"),
        ("drill guard removed", "assets/site.js", replace_once(
            "assets/site.js", "var level = drill ? 2 : headingLevel(heading);", "var level = headingLevel(heading);"),
         "missing drill boundary protection"),
        ("later print override", "assets/style.css", replace_once(
            "assets/style.css", ".answer-disclosure { border: 0;",
            ".markdown-section:not(.print-with-answers) .answer-disclosure { display: block !important; }\n"
            "  .answer-disclosure { border: 0;"), "conflicting student print"),
        ("premature worked example", chapter, replace_once(
            chapter, "RLE preserves each original run", "\n\n## Worked Example 12\n\nRLE preserves each original run"),
         "drill answer interrupted"),
        ("unlabelled search subheading", chapter, replace_once(
            chapter, "2. `1000000000000011 = 32771", "#### Conversion notes\n\n2. `1000000000000011 = 32771"),
         "searchable answer subheading"),
        ("removed complete practice pair", "coverage.md", replace_once(
            "coverage.md", "[ordered/random file drill](a2-9618/chapter-13.md#ordered-file-processing-drill) — TD1–3; "
            "[answers](a2-9618/chapter-13.md#ordered-file-processing-drill-answers) — TD1–3; ", ""),
         "missing reviewed task"),
        ("unrelated valid task", "coverage.md", replace_once(
            "coverage.md", "— QC1; [answers](ig-0478/chapter-1.md#quick-check-answers) — QC1",
            "— QC2; [answers](ig-0478/chapter-1.md#quick-check-answers) — QC2"), "missing reviewed task"),
        ("omitted complement section", "coverage.md", replace_once(
            "coverage.md", "; [One's complement and two's complement](as-9618/chapter-1.md#one39s-complement-and-two39s-complement)",
            ""), "missing reviewed teaching target"),
        ("unrelated valid teaching target", "coverage.md", replace_once(
            "coverage.md", "#_321-input-and-output-devices", "#other-required-output-devices"),
         "missing reviewed teaching target"),
        ("invented subpart", "coverage.md", replace_once(
            "coverage.md", "— EP1(e); [answers](as-9618/chapter-8.md#mark-scheme) — EP1(e)",
            "— EP1(z); [answers](as-9618/chapter-8.md#mark-scheme) — EP1(z)"), "invalid question/answer pair"),
        ("invalid subpart range", "coverage.md", replace_once(
            "coverage.md", "— EP1(a–c); [answers](ig-0478/chapter-1.md#question-1-mark-scheme) — EP1(a–c)",
            "— EP1(a–z); [answers](ig-0478/chapter-1.md#question-1-mark-scheme) — EP1(a–z)"),
         "invalid question/answer pair"),
        ("AO row changed", "as-9618/paper-1-review.md", replace_once(
            "as-9618/paper-1-review.md", "| 1 Information representation | 10 | 6 | 4 |",
            "| 1 Information representation | 10 | 7 | 4 |"), "AO allocation disagrees"),
        ("AO columns changed", "as-9618/paper-1-review.md", replace_once(
            "as-9618/paper-1-review.md", "| 1 Information representation | 10 | 6 | 4 |",
            "| 1 Information representation | 10 | 7 | 3 |"), "AO column sums disagree"),
        ("drill answer interrupted", chapter, replace_once(
            chapter, "2. `1000000000000011 = 32771",
            "### Further results\n\n2. `1000000000000011 = 32771"), "drill answer interrupted"),
        ("file answer interrupted", "ig-0478/chapter-8.md", replace_once(
            "ig-0478/chapter-8.md", "#### File-operation check answers",
            "#### File-operation check answers\nFirst point\n#### More"), "drill answer interrupted"),
        ("quick check interrupted", chapter, replace_once(
            chapter, "## Quick Check Answers", "## Quick Check Answers\nFirst point\n## Extra"),
         "quick check answers interrupted"),
        ("grouped answer interrupted", "ig-0478/chapter-7.md", replace_once(
            "ig-0478/chapter-7.md", "### 20 Marks Practice Indicative Marking Points",
            "### 20 Marks Practice Indicative Marking Points\nFirst point\n### More"), "answer interrupted"),
        ("commented folding call", "assets/site.js", replace_once(
            "assets/site.js", "foldAnswers(template.content);", "// foldAnswers(template.content);"), "missing foldAnswers call"),
        ("inverted student print rule", "assets/style.css", replace_once(
            "assets/style.css", ".answer-disclosure > summary { display: none !important; }",
            ".answer-disclosure > summary { display: block !important; }"), "missing student print answer exclusion"),
        ("duplicate explicit ID", chapter, replace_once(
            chapter, "## Compression", '<span id="why-computers-use-binary"></span>\n\n## Compression'),
         "duplicate rendered id"),
        ("swapped MS topics", chapter, swap_sources, "missing MS location"),
        ("wrong QP subquestion page", "a2-9618/chapter-19.md", replace_once(
            "a2-9618/chapter-19.md", "9618_w25_qp_41.pdf#page=11", "9618_w25_qp_41.pdf#page=10"),
         "missing QP location Q3(f)"),
        ("valid but mismatched teaching heading", "coverage.md", replace_once(
            "coverage.md", "#why-computers-use-binary", "#compression"), "points to a different heading"),
        ("invented QC number", "coverage.md", replace_once(
            "coverage.md", "— QC1; [answers](ig-0478/chapter-1.md#quick-check-answers) — QC1",
            "— QC99; [answers](ig-0478/chapter-1.md#quick-check-answers) — QC99"), "invalid question/answer pair"),
        ("missing first drill key", "coverage.md", replace_once(
            "coverage.md", "; [answers](a2-9618/chapter-13.md#ordered-file-processing-drill-answers) — TD1–3",
            ""), "practice evidence must name a question and its answers"),
        ("wrong drill on same page", "coverage.md", replace_once(
            "coverage.md", "#ordered-file-processing-drill-answers", "#class-object-and-hashing-methods-drill-answers"),
         "invalid question/answer pair"),
        ("low-contrast outline", "assets/style.css", mutate_focus_colour, "focus contrast below 3:1"),
        ("duplicate practical test", "a2-9618/paper-4-review.md", mutate_practical_tests, "four distinct passing test records"),
        ("non-finite race time", "a2-9618/paper-4-review-2.md", mutate_race_time, "Java smoke test Paper4BQuestion1 failed"),
        ("unfolded marking points", "assets/site.js", mutate_answer_heading, "missing indicative marking point disclosure"),
        ("open answers in student print", "assets/style.css", mutate_student_print, "missing student print answer exclusion"),
        ("count output unmarked", "as-9618/paper-2-review-2.md", mutate_count_output, "must award credit for reporting the count"),
        ("integer READFILE target", "a2-9618/chapter-13.md", mutate_readfile_type, "READFILE must read text into a STRING"),
        ("missing objective", "coverage.md", mutate_delete_objective, "missing syllabus objective ID"),
        ("duplicate objective", "coverage.md", mutate_duplicate_objective, "duplicate syllabus objective ID"),
        ("unknown objective", "coverage.md", mutate_unknown_objective, "unknown syllabus objective ID"),
        ("partial status", "coverage.md", mutate_invalid_status, "syllabus objective is not covered"),
        ("approximate heading suffix", "coverage.md",
         replace_once("coverage.md", "#why-computers-use-binary", "#number-systems"), "stale teaching anchor"),
        ("numeric ID missing its prefix", "coverage.md",
         replace_once("coverage.md", "#_10-mark-quick-check", "#10-mark-quick-check"), "stale practice anchor"),
        ("wrong apostrophe ID", "coverage.md",
         replace_once("coverage.md", "#flynn39s-four-architectures", "#flynns-four-architectures"), "stale teaching anchor"),
        ("renamed marking heading", chapter,
         replace_once(chapter, heading, "#### Question 1 Scoring Notes"), "unfolded answer after #"),
        ("interrupted answer", chapter,
         replace_once(chapter, heading, heading + "\n#### Results"), "empty or unfolded answer"),
        ("partially exposed answer", chapter, replace_once(
            chapter, heading + "\n(a)", heading + "\nFirst result\n\n## Results\n(a)"), "answer interrupted by Results"),
        ("stale AS paper version", "as-9618/paper-2-review-2.md",
         replace_once("as-9618/paper-2-review-2.md", "Version 3", "Version 2"), "missing or stale 9618 syllabus version"),
        ("stale syllabus digest", manifest, replace_once(
            manifest, "eac7dddfa6868364b4bf65b5175565ac220ebc61423403a37815882e2c290f4d",
            "c8a4c6d033c07c6d8025689abed5ef481d581c28bae640986d275303ed6c08bc"),
         "9618 syllabus identity does not match the reviewed PDF"),
        ("wrong MS subquestion page", "ig-0478/chapter-5.md", replace_once(
            "ig-0478/chapter-5.md", "0478_w25_ms_11.pdf#page=10", "0478_w25_ms_11.pdf#page=9"),
         "missing MS location Q4(c)"),
        ("wrong MS mirror", "as-9618/chapter-12.md", replace_once(
            "as-9618/chapter-12.md", "bestexamhelp.com", "example.invalid"), "missing MS location Q8(b)"),
        ("missing answer", "coverage.md", mutate_remove_answer, "practice evidence must name a question and its answers"),
        ("collapsed reviewed scope", "coverage.md", mutate_collapse_reviewed_scope, "omits reviewed Notes-and-guidance scope"),
        ("collapsed atomic conversion", "coverage.md", mutate_collapse_atomic_matrix, "omits reviewed Notes-and-guidance scope"),
        ("collapsed algorithm scope", "coverage.md", mutate_collapse_algorithm_scope, "omits reviewed Notes-and-guidance scope"),
        ("missing storage example", "coverage.md", mutate_remove_storage_example, "omits reviewed Notes-and-guidance scope"),
        ("missing targeted answer", "coverage.md", mutate_remove_targeted_answer, "practice evidence must name a question and its answers"),
        ("unbalanced Markdown fence", "a2-9618/chapter-19.md", mutate_markdown_fence, "unclosed fenced code block"),
        ("misnumbered answer", "ig-0478/paper-2-review.md", mutate_answer_part, "answer part numbers do not match"),
        ("wrong drill total", "ig-0478/chapter-7.md", mutate_drill_total, "marks total 40, expected 28"),
        ("Python endpoint regression", "ig-0478/chapter-8.md", mutate_python_behaviour, "Python example 1 failed"),
        ("AS Java parameter regression", "as-9618/chapter-11.md", mutate_as_java_behaviour, "Java smoke test Ch11JavaParameters failed"),
        ("relative link regression", "index.html", mutate_relative_links, "missing relative Markdown link resolution"),
        ("duplicate source ID", "audit/source-manifest.csv", mutate_duplicate_source_id, "duplicate source ID"),
        ("invalid source hash", "audit/source-manifest.csv", mutate_invalid_source_hash, "invalid SHA-256"),
        ("missing registered source", "audit/source-manifest.csv", mutate_missing_registered_source, "missing registered source ID: 9618-MS-41-MJ24"),
        ("unsupported Cambridge claim", "ig-0478/chapter-1.md", mutate_unsupported_source_phrase, "student page contains banned editorial text: Cambridge accepts"),
        ("unregistered official label", "ig-0478/chapter-1.md", mutate_unregistered_official_label, "official/MS-aligned label lacks a registered source ID"),
        ("subject version regression", "ig-0478/chapter-1.md", mutate_subject_version, "missing course/Paper/syllabus-version metadata"),
        ("0478 ROUND arity regression", "ig-0478/chapter-8.md", mutate_round_arity, "0478 ROUND must use ROUND(value, places)"),
        ("0478 nested ROUND arity", "ig-0478/chapter-8.md", replace_once(
            "ig-0478/chapter-8.md", "ROUND(RectangleArea(Width, Height), 2)",
            "ROUND(Width, 2) + ROUND(RectangleArea(Width, Height))"),
         "0478 ROUND must use ROUND(value, places)"),
        ("9618 random routine regression", "as-9618/chapter-1.md", mutate_9618_random_name, "9618 content must use RAND(x), not 0478 RANDOM()"),
        ("IGCSE language-scope regression", "ig-0478/paper-2-review.md", mutate_ig_language_scope, "missing syllabus-alignment evidence"),
        ("dictionary explanation replaced by placeholder", "a2-9618/chapter-19.md",
         replace_dictionary_explanation, "dictionary explanation missing unique keys"),
        ("missing semantic audit row", "audit/stage7-a2-semantic-audit.csv", mutate_missing_semantic_audit_row, "semantic audit has 82 rows, expected 83"),
        ("unverified semantic audit row", "audit/stage7-a2-semantic-audit.csv", mutate_unverified_semantic_audit, "final status must be verified"),
        ("unknown semantic audit source", "audit/stage7-a2-semantic-audit.csv", mutate_unknown_audit_source, "unknown official source ID"),
    ]

    with tempfile.TemporaryDirectory(prefix="cs-web-checklist-negative-") as temp_dir:
        copy_root = Path(temp_dir) / "repo"
        shutil.copytree(
            ROOT,
            copy_root,
            ignore=shutil.ignore_patterns(".git", "__pycache__", ".DS_Store"),
        )

        failures: list[str] = []
        for name, relative_path, mutate, expected_message in rejected_controls:
            # Keep every control on the same snapshot even if the author keeps editing.
            target = copy_root / relative_path
            original = target.read_bytes()
            try:
                mutate(copy_root)
                result = run_checker(copy_root)
            finally:
                target.write_bytes(original)
            combined = result.stdout + result.stderr
            if result.returncode == 0 or expected_message not in combined:
                failures.append(
                    f"{name}: expected rejection containing {expected_message!r}, "
                    f"got exit {result.returncode}"
                )
            else:
                print(f"PASS (rejected): {name}")

        for label, relative, original_text, replacement in [
            ("equivalent student print callback", "assets/site.js", "function () { window.print(); }",
             "() => window.print()"),
            ("equivalent afterprint callback", "assets/site.js", "'afterprint', function () {",
             "'afterprint', () => {"),
            ("trailing spaces on a solution heading", chapter, heading, heading + "  "),
            ("count at start of both branches", "as-9618/paper-2-review-2.md",
             "OUTPUT count\nIF count is greater than zero\n    OUTPUT total divided by count\nELSE",
             "IF count is greater than zero\n    OUTPUT count\n    OUTPUT total divided by count\nELSE\n    OUTPUT count"),
        ]:
            target = copy_root / relative
            saved = target.read_bytes()
            try:
                replace_once(relative, original_text, replacement)(copy_root)
                result = run_checker(copy_root)
                if result.returncode:
                    failures.append(f"{label} rejected: {result.stdout[:250]}")
                else:
                    print(f"PASS (accepted): {label}")
            finally:
                target.write_bytes(saved)

        check_reuse_warnings(copy_root, failures)
        replace_dictionary_explanation(
            copy_root,
            "Use a hash table to map distinct keys to values. Add an entry, look up its value "
            "or remove it by key. With linear probing, mark a removed slot so searches continue.",
        )
        semantic_result = run_checker(copy_root)
        if semantic_result.returncode != 0:
            reason = (semantic_result.stdout + semantic_result.stderr).strip()
            failures.append(f"valid dictionary paraphrase rejected: {reason}")
        else:
            print("PASS (accepted): equivalent dictionary explanation")

    if failures:
        print("Negative-control failures:", file=sys.stderr)
        for failure in failures:
            print(f"- {failure}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
