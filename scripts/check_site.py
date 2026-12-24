#!/usr/bin/env python3
"""Run dependency-free structural checks for the Docsify revision site."""

from __future__ import annotations

import csv
import json
import re
import shutil
import string
import subprocess
import sys
import tempfile
import textwrap
import xml.etree.ElementTree as ET
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]
COURSE_RANGES = {
    "ig-0478": range(1, 11),
    "as-9618": range(1, 13),
    "a2-9618": range(13, 21),
}
EXPECTED_CHAPTERS = {
    ROOT / course / f"chapter-{number}.md"
    for course, numbers in COURSE_RANGES.items()
    for number in numbers
}
IG_REVIEW_PAGE = ROOT / "ig-0478" / "paper-2-review.md"
IG_REVIEW_PAGE_2 = ROOT / "ig-0478" / "paper-2-review-2.md"
IG_PAPER1_REVIEW_PAGE = ROOT / "ig-0478" / "paper-1-review.md"
IG_PAPER1_REVIEW_PAGE_2 = ROOT / "ig-0478" / "paper-1-review-2.md"
AS_REVIEW_PAGE = ROOT / "as-9618" / "paper-2-review.md"
AS_REVIEW_PAGE_2 = ROOT / "as-9618" / "paper-2-review-2.md"
AS_PAPER1_REVIEW_PAGE = ROOT / "as-9618" / "paper-1-review.md"
AS_PAPER1_REVIEW_PAGE_2 = ROOT / "as-9618" / "paper-1-review-2.md"
A2_PAPER3_REVIEW_PAGE = ROOT / "a2-9618" / "paper-3-review.md"
A2_PAPER3_REVIEW_PAGE_2 = ROOT / "a2-9618" / "paper-3-review-2.md"
A2_REVIEW_PAGE = ROOT / "a2-9618" / "paper-4-review.md"
A2_REVIEW_PAGE_2 = ROOT / "a2-9618" / "paper-4-review-2.md"
REVIEW_PAGES = {
    IG_PAPER1_REVIEW_PAGE,
    IG_PAPER1_REVIEW_PAGE_2,
    IG_REVIEW_PAGE,
    IG_REVIEW_PAGE_2,
    AS_PAPER1_REVIEW_PAGE,
    AS_PAPER1_REVIEW_PAGE_2,
    AS_REVIEW_PAGE,
    AS_REVIEW_PAGE_2,
    A2_PAPER3_REVIEW_PAGE,
    A2_PAPER3_REVIEW_PAGE_2,
    A2_REVIEW_PAGE,
    A2_REVIEW_PAGE_2,
}
HUB_PAGES = {ROOT / course / "README.md" for course in COURSE_RANGES}
COURSE_SIDEBARS = {ROOT / course / "_sidebar.md" for course in COURSE_RANGES}
SHARED_PAGES = {ROOT / "exam-technique.md", ROOT / "syllabus-versions.md"}
CONTENT_PAGES = EXPECTED_CHAPTERS | REVIEW_PAGES | HUB_PAGES | SHARED_PAGES
SOURCE_MANIFEST = ROOT / "audit" / "source-manifest.csv"
SOURCE_MANIFEST_COLUMNS = [
    "source_id",
    "syllabus_code",
    "document_type",
    "exam_cycle_or_series",
    "paper",
    "version",
    "official_url",
    "sha256",
    "audited_at",
    "authority_level",
    "scope",
    "limitations",
]
SYLLABUS_9618_VERSION = "3"
SYLLABUS_9618_ID = f"9618-SYL-2027-2029-V{SYLLABUS_9618_VERSION}"
SYLLABUS_9618_SHA256 = "eac7dddfa6868364b4bf65b5175565ac220ebc61423403a37815882e2c290f4d"
REQUIRED_SOURCE_IDS = {
    "0478-SYL-2026-2028-V6",
    "0478-UPD-2026-2028-V6",
    SYLLABUS_9618_ID,
    "9618-PSG-2027-2029-V1",
    "0478-MS-11-MJ24",
    "0478-MS-21-MJ24",
    "0478-ER-MJ24",
    "0478-SMS-1B-2023",
    "0478-SMS-2B-2023",
    "9618-MS-11-MJ24",
    "9618-MS-21-MJ24",
    "9618-MS-31-MJ24",
    "9618-MS-41-MJ24",
    "9618-ER-MJ24",
    "9618-SMS-1-2021",
    "9618-SMS-2-2021",
    "9618-SMS-3-2021",
    "9618-SMS-4-2021",
}
CURRENT_AUTHORITY_SOURCE_IDS = {
    "0478-SYL-2026-2028-V6",
    "0478-UPD-2026-2028-V6",
    SYLLABUS_9618_ID,
    "9618-PSG-2027-2029-V1",
}
SEMANTIC_AUDIT_FILES = {
    "IG": (ROOT / "audit" / "stage5-igcse-semantic-audit.csv", 133),
    "AS": (ROOT / "audit" / "stage6-as-semantic-audit.csv", 178),
    "A2": (ROOT / "audit" / "stage7-a2-semantic-audit.csv", 83),
}
SEMANTIC_AUDIT_COLUMNS = [
    "objective_id",
    "initial_status",
    "final_status",
    "official_source",
    "official_pages",
    "audit_finding",
    "repair",
]
ALLOWED_INITIAL_AUDIT_STATUSES = {
    "verified",
    "partial",
    "missing",
    "missing_teaching",
    "incorrect",
    "incorrect_scope",
    "unsupported_marking_claim",
    "imprecise_evidence",
    "out_of_scope_practice",
}

# One base ID for every top-level "Candidates should be able to" action in the
# locked syllabus versions. High-risk compound actions are replaced below by
# child IDs so independently assessable operations cannot share one opaque row.
# This remains a structural inventory: semantic sufficiency is still reviewed
# against the official PDFs.
SYLLABUS_OBJECTIVE_COUNTS = {
    "IG": {
        "1.1": 10, "1.2": 3, "1.3": 4, "2.1": 6, "2.2": 4, "2.3": 2,
        "3.1": 5, "3.2": 3, "3.3": 6, "3.4": 4, "4.1": 4, "4.2": 5,
        "5.1": 6, "5.2": 2, "5.3": 2, "6.1": 2, "6.2": 3, "6.3": 3,
        "7": 9, "8.1": 15, "8.2": 3, "8.3": 2, "9": 4, "10": 3,
    },
    "AS": {
        "1.1": 7, "1.2": 7, "1.3": 3, "2.1": 15, "3.1": 8, "3.2": 6,
        "4.1": 8, "4.2": 5, "4.3": 2, "5.1": 4, "5.2": 4, "6.1": 6,
        "6.2": 3, "7.1": 5, "8.1": 7, "8.2": 2, "8.3": 5, "9.1": 2,
        "9.2": 9, "10.1": 2, "10.2": 4, "10.3": 2, "10.4": 4,
        "11.1": 3, "11.2": 2, "11.3": 7, "12.1": 4, "12.2": 2,
        "12.3": 8,
    },
    "A2": {
        "13.1": 4, "13.2": 3, "13.3": 5, "14.1": 4, "14.2": 4,
        "15.1": 5, "15.2": 4, "16.1": 4, "16.2": 4, "17.1": 3,
        "18.1": 4, "19.1": 5, "19.2": 2, "20.1": 5, "20.2": 2,
    },
}
BASE_SYLLABUS_OBJECTIVE_IDS = frozenset(
    f"{course}-{section}-{number:02d}"
    for course, sections in SYLLABUS_OBJECTIVE_COUNTS.items()
    for section, count in sections.items()
    for number in range(1, count + 1)
)
REPLACED_COMPOUND_OBJECTIVE_IDS = frozenset({
    "IG-3.2-03",
    "IG-7-01", "IG-7-02", "IG-7-03", "IG-7-04", "IG-7-05", "IG-7-09",
    "IG-8.3-02",
    "IG-10-03",
    "AS-2.1-03", "AS-2.1-05",
    "AS-9.1-01",
    "AS-9.2-05", "AS-9.2-06", "AS-9.2-07",
    "AS-10.4-02", "AS-10.4-03", "AS-10.4-04",
    "AS-11.1-01", "AS-11.1-02", "AS-11.2-01",
    "AS-11.3-01", "AS-11.3-03", "AS-11.3-04",
    "AS-12.2-01",
    "AS-12.3-01", "AS-12.3-04", "AS-12.3-05", "AS-12.3-07", "AS-12.3-08",
    "A2-19.1-01", "A2-19.1-02", "A2-19.1-03", "A2-19.1-04",
    "A2-19.2-01",
    "A2-20.1-02", "A2-20.1-03", "A2-20.1-04", "A2-20.1-05",
    "A2-20.2-01", "A2-20.2-02",
})
ATOMIC_CHILD_OBJECTIVE_IDS = frozenset({
    "IG-3.2-03a", "IG-3.2-03b",
    "IG-7-01a", "IG-7-01b", "IG-7-01c", "IG-7-01d",
    "IG-7-02a", "IG-7-02b", "IG-7-02c",
    "IG-7-03a", "IG-7-03b",
    "IG-7-04a", "IG-7-04b", "IG-7-04c", "IG-7-04d",
    "IG-7-05a", "IG-7-05b",
    "IG-7-09a", "IG-7-09b", "IG-7-09c",
    "IG-8.3-02a", "IG-8.3-02b", "IG-8.3-02c",
    "IG-10-03a", "IG-10-03b", "IG-10-03c",
    "IG-10-03d", "IG-10-03e", "IG-10-03f",
    "IG-10-03g", "IG-10-03h", "IG-10-03i",
    "AS-2.1-03a", "AS-2.1-03b", "AS-2.1-05a", "AS-2.1-05b",
    "AS-9.1-01a", "AS-9.1-01b", "AS-9.1-01c",
    "AS-9.2-05a", "AS-9.2-05b", "AS-9.2-05c",
    "AS-9.2-06a", "AS-9.2-06b", "AS-9.2-07a", "AS-9.2-07b",
    "AS-10.4-02a", "AS-10.4-02b",
    "AS-10.4-03a", "AS-10.4-03b", "AS-10.4-03c",
    "AS-10.4-04a", "AS-10.4-04b", "AS-10.4-04c",
    "AS-11.1-01a", "AS-11.1-01b",
    "AS-11.1-02a", "AS-11.1-02b", "AS-11.1-02c",
    "AS-11.1-02d", "AS-11.1-02e",
    "AS-11.2-01a", "AS-11.2-01b", "AS-11.2-01c",
    "AS-11.2-01d", "AS-11.2-01e",
    "AS-11.3-01a", "AS-11.3-01b",
    "AS-11.3-03a", "AS-11.3-03b",
    "AS-11.3-04a", "AS-11.3-04b",
    "AS-12.2-01a", "AS-12.2-01b", "AS-12.2-01c",
    "AS-12.3-01a", "AS-12.3-01b",
    "AS-12.3-04a", "AS-12.3-04b",
    "AS-12.3-05a", "AS-12.3-05b",
    "AS-12.3-07a", "AS-12.3-07b",
    "AS-12.3-08a", "AS-12.3-08b",
    "A2-19.1-01a", "A2-19.1-01b",
    "A2-19.1-02a", "A2-19.1-02b",
    "A2-19.1-03a", "A2-19.1-03b", "A2-19.1-03c", "A2-19.1-03d",
    "A2-19.1-03e", "A2-19.1-03f", "A2-19.1-03g", "A2-19.1-03h",
    "A2-19.1-03i", "A2-19.1-03j",
    "A2-19.1-04a", "A2-19.1-04b", "A2-19.1-04c", "A2-19.1-04d",
    "A2-19.1-04e",
    "A2-19.2-01a", "A2-19.2-01b", "A2-19.2-01c",
    "A2-20.1-02a", "A2-20.1-02b",
    "A2-20.1-03a", "A2-20.1-03b",
    "A2-20.1-04a", "A2-20.1-04b", "A2-20.1-04c",
    "A2-20.1-05a", "A2-20.1-05b",
    "A2-20.2-01a", "A2-20.2-01b", "A2-20.2-01c",
    "A2-20.2-02a", "A2-20.2-02b",
})
EXPECTED_SYLLABUS_OBJECTIVE_IDS = (
    BASE_SYLLABUS_OBJECTIVE_IDS - REPLACED_COMPOUND_OBJECTIVE_IDS
) | ATOMIC_CHILD_OBJECTIVE_IDS

# High-risk Notes-and-guidance lists that must remain explicit in the register.
# This protects the independently reviewed scope wording from later being
# collapsed back to phrases such as "required devices" or "specified set".
OBJECTIVE_REQUIREMENT_TERMS = {
    "IG-2.1-02": ("header", "payload", "trailer", "destination", "packet number", "originator"),
    "IG-3.2-01": ("barcode", "qr", "digital camera", "keyboard", "microphone", "optical mouse", "resistive", "capacitive", "infra-red", "2d", "3d"),
    "IG-3.2-02": ("actuator", "dlp", "lcd", "inkjet", "laser", "3d", "led", "speaker"),
    "IG-3.2-03a": ("acoustic", "accelerometer", "flow", "gas", "humidity", "infra-red", "level", "light", "magnetic-field", "moisture", "ph", "pressure", "proximity", "temperature"),
    "IG-3.3-03": ("hdd", "platters", "tracks", "sectors", "cd", "dvd", "blu-ray", "pits", "lands", "nand", "nor", "ssd", "sd card", "usb drive"),
    "IG-4.1-02": ("file", "interrupt", "interface", "peripheral", "driver", "memory", "multitasking", "application-platform", "security", "user-account"),
    "IG-4.2-05": ("code editor", "run-time", "translator", "diagnostics", "auto-completion", "auto-correction", "prettyprint"),
    "IG-5.3-01": ("brute force", "interception", "ddos", "hacking", "virus", "worm", "trojan", "spyware", "adware", "ransomware", "pharming", "phishing", "social engineering"),
    "IG-5.3-02": ("access levels", "anti-malware", "username", "password", "biometric", "two-step", "updates", "spelling", "tone", "url", "firewalls", "privacy", "proxy", "ssl"),
    "IG-6.1-02": ("industry", "transport", "agriculture", "weather", "gaming", "lighting", "science"),
    "IG-6.2-03": ("industry", "transport", "agriculture", "medicine", "domestic", "entertainment"),
    "IG-7-01a": ("analysis", "abstraction", "decomposition", "problem", "requirements"),
    "IG-7-01b": ("design", "decomposition", "structure diagrams", "flowcharts", "pseudocode"),
    "IG-7-01c": ("coding", "program code", "iterative testing"),
    "IG-7-01d": ("testing", "test data"),
    "IG-7-02a": ("system", "subsystems", "further subsystems"),
    "IG-7-02b": ("inputs", "processes", "outputs", "storage"),
    "IG-7-02c": ("design", "construct", "structure diagrams", "flowcharts", "pseudocode"),
    "IG-7-03a": ("purpose", "algorithm"),
    "IG-7-03b": ("processes", "algorithm"),
    "IG-7-04a": ("linear search",),
    "IG-7-04b": ("bubble sort",),
    "IG-7-04c": ("totalling", "counting"),
    "IG-7-04d": ("maximum", "minimum", "average"),
    "IG-7-05a": ("need", "range", "length", "type", "presence", "format", "check-digit"),
    "IG-7-05b": ("need", "visual-check", "double-entry"),
    "IG-7-06": ("normal", "abnormal", "extreme", "boundary"),
    "IG-7-07": ("variables", "outputs", "user prompts", "each step"),
    "IG-7-09a": ("write", "amend", "pseudocode"),
    "IG-7-09b": ("write", "amend", "program code"),
    "IG-7-09c": ("write", "amend", "flowcharts"),
    "IG-8.3-02a": ("open", "close", "mode"),
    "IG-8.3-02b": ("read", "write", "single", "items"),
    "IG-8.3-02c": ("read", "write", "lines", "text"),
    "IG-9-02": ("text", "character", "boolean", "integer", "real", "date/time"),
    "IG-9-04": ("select", "from", "where", "order by", "ascending", "descending", "sum", "count", "and", "or", "output"),
    "IG-10-02": ("not", "and", "or", "nand", "nor", "xor", "binary", "input"),
    "IG-10-03a": ("circuit", "problem statement", "unsimplified"),
    "IG-10-03b": ("circuit", "logic expression", "unsimplified"),
    "IG-10-03c": ("circuit", "truth table", "unsimplified"),
    "IG-10-03d": ("truth table", "problem statement"),
    "IG-10-03e": ("truth table", "logic expression"),
    "IG-10-03f": ("truth table", "logic circuit"),
    "IG-10-03g": ("logic expression", "problem statement"),
    "IG-10-03h": ("logic expression", "logic circuit"),
    "IG-10-03i": ("logic expression", "truth table"),
    "AS-2.1-03a": ("client-server", "peer-to-peer", "subnetwork", "roles", "benefits", "drawbacks"),
    "AS-2.1-03b": ("justify", "situation"),
    "AS-2.1-05a": ("bus", "star", "mesh", "hybrid", "packets"),
    "AS-2.1-05b": ("justify", "situation"),
    "AS-2.1-06": ("public", "private", "benefits", "drawbacks"),
    "AS-2.1-07": ("copper", "fibre", "radio", "wi-fi", "microwave", "satellite"),
    "AS-2.1-08": ("switch", "server", "nic", "wnic", "wap", "cables", "bridge", "repeater"),
    "AS-2.1-11": ("real-time", "on-demand", "bit rate", "broadband", "buffer"),
    "AS-2.1-13": ("modem", "pstn", "dedicated", "cell-phone"),
    "AS-2.1-14": ("ipv4", "ipv6", "subnet", "device", "public", "private", "security", "static", "dynamic"),
    "AS-3.1-03": ("laser", "3d", "microphone", "speaker", "magnetic", "solid-state", "optical", "touchscreen", "vr"),
    "AS-4.2-04": ("data-movement", "input/output", "arithmetic", "unconditional", "conditional", "compare", "ldm", "ldd", "ldi", "ldx", "ldr", "mov", "sto", "add", "sub", "inc", "dec", "jmp", "cmp", "cmi", "jpe", "jpn", "in", "out", "end"),
    "AS-9.1-01a": ("need", "benefits", "abstraction"),
    "AS-9.2-05a": ("document", "algorithm", "structured english"),
    "AS-9.2-05b": ("document", "algorithm", "flowchart"),
    "AS-9.2-05c": ("document", "algorithm", "pseudocode"),
    "AS-9.2-06a": ("pseudocode", "structured english"),
    "AS-9.2-06b": ("pseudocode", "flowchart"),
    "AS-9.2-07a": ("flowchart", "structured english"),
    "AS-9.2-07b": ("flowchart", "pseudocode"),
    "AS-11.3-03a": ("no", "one", "more than one", "parameter"),
    "AS-11.3-03b": ("by value", "by reference"),
    "AS-11.3-04b": ("returned value", "replaces", "call", "expression"),
    "AS-11.3-06": ("procedure", "function", "header", "interface", "parameter", "argument", "return-value"),
    "AS-12.3-04a": ("dry-run", "walkthrough", "white-box", "black-box", "integration", "alpha", "beta", "acceptance", "stub"),
    "AS-12.3-04b": ("select", "test data", "testing method"),
    "AS-12.3-05a": ("need", "contents", "test strategy"),
    "AS-12.3-05b": ("need", "contents", "test plan"),
    "AS-12.3-07a": ("need", "continuing", "maintenance"),
    "AS-12.3-07b": ("corrective", "adaptive", "perfective"),
    "AS-12.3-08a": ("analyse", "existing program"),
    "AS-12.3-08b": ("amend", "existing program", "enhance", "functionality"),
    "AS-9.1-01b": ("purpose", "abstraction"),
    "AS-9.1-01c": ("abstract", "model", "essential"),
    "AS-10.4-02a": ("features", "stack", "queue", "linked list"),
    "AS-10.4-02b": ("justify", "stack", "queue", "linked-list", "situation"),
    "AS-10.4-03a": ("add", "edit", "delete", "stack"),
    "AS-10.4-03b": ("add", "edit", "delete", "queue"),
    "AS-10.4-03c": ("add", "edit", "delete", "linked-list"),
    "AS-10.4-04a": ("array", "stack"),
    "AS-10.4-04b": ("array", "queue"),
    "AS-10.4-04c": ("array", "linked list"),
    "AS-11.1-01a": ("pseudocode", "flowchart"),
    "AS-11.1-01b": ("pseudocode", "structured english"),
    "AS-11.1-02a": ("declare", "initialise", "constants"),
    "AS-11.1-02b": ("declare", "variables"),
    "AS-11.1-02c": ("assign", "variables"),
    "AS-11.1-02d": ("arithmetic", "logical", "expressions"),
    "AS-11.1-02e": ("keyboard", "console"),
    "AS-11.2-01a": ("if", "else", "nested"),
    "AS-11.2-01b": ("case",),
    "AS-11.2-01c": ("count-controlled", "loops"),
    "AS-11.2-01d": ("post-condition", "loops"),
    "A2-15.2-04": ("simplify", "benefits of using k-maps"),
    "AS-11.2-01e": ("pre-condition", "loops"),
    "AS-12.2-01a": ("purpose", "structure chart"),
    "AS-12.2-01b": ("construct", "structure chart", "decompose", "parameters", "modules", "procedures", "functions"),
    "AS-12.2-01c": ("derive", "pseudocode", "structure chart"),
}
OVERVIEW_CONTRACTS = {
    ROOT / "ig-0478" / "chapter-1.md": (
        "## Chapter at a Glance",
        "_3-one-page-mind-map",
        ["Convert values", "Calculate storage", "Represent media", "Choose compression"],
    ),
    ROOT / "ig-0478" / "chapter-2.md": (
        "## Chapter at a Glance",
        "_chapter-2-at-a-glance",
        ["Trace packet delivery", "Select transmission", "Detect errors", "Protect messages"],
    ),
    ROOT / "ig-0478" / "chapter-3.md": (
        "## Chapter at a Glance",
        "_chapter-3-at-a-glance",
        [
            "Trace processor operation",
            "Select devices and sensors",
            "Explain data storage",
            "Connect network hardware",
        ],
    ),
    ROOT / "ig-0478" / "chapter-4.md": (
        "## Chapter at a Glance",
        "_2-chapter-4-overall-mind-map",
        ["Select software", "Handle interrupts", "Translate source code", "Use IDE tools"],
    ),
    ROOT / "ig-0478" / "chapter-5.md": (
        "## Chapter at a Glance",
        "_chapter-5-at-a-glance",
        [
            "Trace a web request",
            "Secure web use",
            "Explain digital currency",
            "Match threats to controls",
        ],
    ),
    ROOT / "ig-0478" / "chapter-6.md": (
        "## Chapter at a Glance",
        "_9-final-one-page-revision-map",
        ["Trace an automated system", "Classify robots", "Explain AI", "Evaluate impacts"],
    ),
    ROOT / "as-9618" / "chapter-1.md": (
        "## Chapter at a Glance",
        "_3-one-page-mind-map",
        [
            "Convert and encode",
            "Calculate multimedia size",
            "Compare representations",
            "Choose compression",
        ],
    ),
    ROOT / "as-9618" / "chapter-2.md": (
        "## Chapter at a Glance",
        "_3-one-page-mind-map",
        ["Choose the network", "Trace the journey", "Select the technology", "Score the marks"],
    ),
    ROOT / "as-9618" / "chapter-3.md": (
        "## Chapter at a Glance",
        "_3-one-page-mind-map",
        [
            "Classify hardware",
            "Compare memory and storage",
            "Trace monitoring and control",
            "Build logic answers",
        ],
    ),
    ROOT / "as-9618" / "chapter-4.md": (
        "## Chapter at a Glance",
        "_3-one-page-mind-map",
        [
            "Trace fetch-decode-execute",
            "Use registers and buses",
            "Handle interrupts",
            "Read assembly code",
        ],
    ),
    ROOT / "as-9618" / "chapter-5.md": (
        "## Chapter at a Glance",
        "_3-one-page-mind-map",
        [
            "Explain OS management",
            "Choose utilities and libraries",
            "Trace translation",
            "Use IDE tools",
        ],
    ),
    ROOT / "as-9618" / "chapter-6.md": (
        "## Chapter at a Glance",
        "_4-one-page-mind-map",
        [
            "Distinguish core terms",
            "Match threats to controls",
            "Validate or verify",
            "Protect integrity",
        ],
    ),
    ROOT / "as-9618" / "chapter-7.md": (
        "## Chapter at a Glance",
        "_3-one-page-mind-map",
        [
            "Apply ethical principles",
            "Explain ownership and licensing",
            "Evaluate AI uses",
            "Balance impacts",
        ],
    ),
    ROOT / "as-9618" / "chapter-8.md": (
        "## Chapter at a Glance",
        "_4-one-page-mind-map",
        ["Model the database", "Normalise to 3NF", "Explain DBMS functions", "Write SQL"],
    ),
    ROOT / "a2-9618" / "chapter-13.md": (
        "## Chapter at a Glance",
        "_3-one-page-mind-map",
        ["Define data types", "Choose file access", "Calculate floating point", "Control range and error"],
    ),
    ROOT / "a2-9618" / "chapter-14.md": (
        "## Chapter at a Glance",
        "_3-one-page-mind-map",
        ["Trace the TCP/IP stack", "Compare switching", "Route packets", "Match protocols"],
    ),
    ROOT / "a2-9618" / "chapter-15.md": (
        "## Chapter at a Glance",
        "_3-one-page-mind-map",
        [
            "Compare processors",
            "Explain parallel processing and VMs",
            "Simplify Boolean expressions",
            "Build logic circuits",
        ],
    ),
    ROOT / "a2-9618" / "chapter-16.md": (
        "## Chapter at a Glance",
        "_3-one-page-mind-map",
        ["Schedule processes", "Manage memory", "Handle interrupts", "Parse and translate code"],
    ),
    ROOT / "a2-9618" / "chapter-17.md": (
        "## Chapter at a Glance",
        "_3-one-page-mind-map",
        [
            "Choose encryption",
            "Secure or verify messages",
            "Establish TLS trust",
            "Evaluate quantum cryptography",
        ],
    ),
    ROOT / "a2-9618" / "chapter-18.md": (
        "## Chapter at a Glance",
        "_3-one-page-mind-map",
        [
            "Model graphs and search",
            "Choose a learning approach",
            "Train a neural network",
            "Evaluate results",
        ],
    ),
}
PHASE2_CHAPTERS = {
    ROOT / "ig-0478" / "chapter-7.md": {
        "worked_examples": 3,
        "topics": [
            "Program Development Life Cycle",
            "linear search",
            "bubble sort",
            "Check digit",
            "double entry",
            "Trace Tables",
        ],
    },
    ROOT / "ig-0478" / "chapter-8.md": {
        "worked_examples": 3,
        "topics": [
            "SUBSTRING",
            "UCASE",
            "LCASE",
            "RANDOM",
            "Two-dimensional array",
            "OPENFILE",
        ],
    },
    ROOT / "ig-0478" / "chapter-9.md": {
        "worked_examples": 2,
        "topics": [
            "Primary Keys",
            "SELECT",
            "WHERE",
            "ORDER BY",
            "SUM",
            "COUNT",
        ],
    },
    ROOT / "ig-0478" / "chapter-10.md": {
        "worked_examples": 2,
        "topics": [
            "../assets/logic-gates.svg",
            "NAND",
            "NOR",
            "XOR/EOR",
            "Expression to circuit",
            "Truth table to circuit",
        ],
    },
}
PHASE3_CHAPTERS = {
    ROOT / "as-9618" / "chapter-9.md": {
        "worked_examples": 3,
        "topics": [
            "Abstraction",
            "Decomposition",
            "Identifier table",
            "Structured English",
            "Stepwise Refinement",
        ],
    },
    ROOT / "as-9618" / "chapter-10.md": {
        "worked_examples": 3,
        "topics": [
            "Records",
            "bubble sort",
            "linear search",
            "OPENFILE",
            "Abstract Data Types",
            "FreeListPointer",
        ],
    },
    ROOT / "as-9618" / "chapter-11.md": {
        "worked_examples": 3,
        "topics": [
            "BYVAL",
            "BYREF",
            "CASE OF",
            "REPEAT ... UNTIL",
            "Efficient Pseudocode",
        ],
    },
    ROOT / "as-9618" / "chapter-12.md": {
        "worked_examples": 3,
        "topics": [
            "Rapid Application Development",
            "stateDiagram-v2",
            "White-box testing",
            "Black-box testing",
            "Stub",
            "Corrective",
            "Adaptive",
            "Perfective",
        ],
    },
}
PHASE4_CHAPTERS = {
    ROOT / "a2-9618" / "chapter-19.md": {
        "worked_examples": 4,
        "topics": [
            "binarySearch",
            "insertionSort",
            "ArrayLinkedList",
            "BinarySearchTree",
            "TwoStackQueue",
            "O(log n)",
            "unwinding",
            "graph",
        ],
    },
    ROOT / "a2-9618" / "chapter-20.md": {
        "worked_examples": 4,
        "topics": [
            "Paper 4 excludes",
            "imperative",
            "Object-Oriented",
            "containment",
            "polymorphism",
            "serial",
            "sequential",
            "random",
            "HashTable",
            "FileNotFoundException",
        ],
    },
}
MARKDOWN_REF_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
HTML_REF_RE = re.compile(r"(?:href|src)=[\"']([^\"']+)[\"']")
HEADING_RE = re.compile(r"^(#{1,6})\s+(\S.*)$")
CDN_RE = re.compile(r"//cdn\.jsdelivr\.net/npm/([^/\"']+)")
EXACT_VERSION_RE = re.compile(r"^[^@]+@\d+\.\d+\.\d+$")
BOLD_MARK_RE = re.compile(r"\*\*\[(\d+)\]\*\*")
JAVA_FENCE_RE = re.compile(
    r"^```java\s*\n(.*?)^```\s*$",
    flags=re.MULTILINE | re.DOTALL,
)


def relative(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def add_error(errors: list[str], path: Path, message: str) -> None:
    errors.append(f"{relative(path)}: {message}")


def check_chapter_inventory(errors: list[str]) -> None:
    actual = set()
    for course in COURSE_RANGES:
        actual.update((ROOT / course).glob("chapter-*.md"))

    for path in sorted(EXPECTED_CHAPTERS - actual):
        errors.append(f"missing chapter: {relative(path)}")
    for path in sorted(actual - EXPECTED_CHAPTERS):
        errors.append(f"unexpected chapter: {relative(path)}")


def markdown_outline(text: str) -> tuple[list[tuple[int, int, str]], dict[int, str], bool]:
    """Read headings and standalone HTML anchors outside fenced examples."""
    headings = []
    anchors = {}
    fence = ""
    lines = text.splitlines()
    for number, line in enumerate(lines, 1):
        if fence:
            if re.fullmatch(rf"{fence[0]}{{{len(fence)},}}", line.strip()):
                fence = ""
            continue
        marker = re.match(r"\s*(`{3,}|~{3,})", line)
        if marker:
            fence = marker.group(1)
            continue
        match = HEADING_RE.match(line)
        if match:
            headings.append((number, len(match[1]), match[2].strip()))
        elif number > 1 and re.fullmatch(r" {0,3}(?:-+|=+)[ \t]*", line):
            # Docsify renders a paragraph immediately followed by an underline
            # as a heading. A rule after a blank line or an ATX title is separate.
            previous = lines[number - 2].strip()
            if previous and not previous.startswith(("#", "~~~", "```", "<", "|")):
                headings.append((number - 1, 1 if "=" in line else 2, previous))
        anchor = re.match(r'''\s*<span\b[^>]*\bid=["']([^"']+)["']''', line)
        if anchor:
            anchors[number] = anchor[1]
    return headings, anchors, bool(fence)


def heading_ids(headings: list[tuple[int, int, str]]) -> dict[int, str]:
    """Mirror Docsify 4.13.1 slugs for this site's ATX headings, in page order."""
    ids = {}
    counts = Counter()
    punctuation = str.maketrans("", "", string.punctuation.replace("-", "").replace("_", ""))
    for number, _, title in headings:
        # A renamed answer subpart can preserve its original search/deep link.
        if explicit := re.search(r" :id=([a-z0-9_-]+)$", title):
            title = explicit[1]
        # Docsify strips punctuation after Marked has escaped the heading text.
        title = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", title)
        title = re.sub(r"<[^>]+>", "", title)
        title = re.sub(r"&(?!#?\w+;)", "&amp;", title).replace("'", "&#39;")
        title = re.sub(r"[A-Z]+", lambda m: m[0].lower(), title)
        slug = re.sub(r"[\u2000-\u206f\u2e00-\u2e7f]", "", title.translate(punctuation))
        slug = re.sub(r"[\s-]+", "-", slug)
        slug = re.sub(r"^(?=[0-9])", "_", slug)
        count = counts[slug]
        ids[number] = f"{slug}-{count}" if count else slug
        counts[slug] += 1
    return ids


def docsify_ids(text: str) -> set[str]:
    headings, anchors, _ = markdown_outline(text)
    return set(heading_ids(headings).values()) | set(anchors.values())


def check_answer_sections(
    errors: list[str],
    path: Path,
    text: str,
    headings: list[tuple[int, int, str]],
    anchors: dict[int, str],
) -> None:
    """Check the markdown boundaries used by foldAnswers, including legacy links."""
    lines = text.splitlines()
    titles = {(level, title.lower()) for _, level, title in headings}
    positions = {n: (level, title.lower()) for n, level, title in headings}
    for line, alias in anchors.items():
        if "mark-scheme" not in alias:
            continue
        # Nothing visible may sit between a legacy answer link and its disclosure.
        n = line + 1
        while n <= len(lines) and not lines[n - 1].strip():
            n += 1
        level, title = positions.get(n, (0, ""))
        if level not in (2, 3, 4) or "indicative marking points" not in title:
            add_error(errors, path, f"unfolded answer after #{alias} on line {line}")

    for index, (n, level, title) in enumerate(headings):
        name = title.lower()
        if level <= 3 and (name.endswith(" drill") or name == "file-operation check"):
            if (level + 1, name + " answers") not in titles:
                add_error(errors, path, f"missing foldable drill answers for {title} on line {n}")
        if name == "10-mark quick check" and (2, "quick check answers") not in titles:
            add_error(errors, path, "missing foldable quick check answers")
        if (name == "20-mark exam practice" and
                not any("indicative marking points" in h.lower() for _, _, h in headings[index + 1:])):
            add_error(errors, path, "missing exam practice answers")

        # The section label itself is visible before the student opens it.
        caption = name.replace("**", "").replace("`", "")
        if ("indicative marking points" in name and not re.fullmatch(
                r"(?:question \d+ |(?:20 marks )?practice |(?:serial|parallel) transmission — )?"
                r"indicative marking points(?: \[\d+\])?", caption)
                or re.search(r"(?:quick check|drill|file-operation check) answers\b.+", caption)):
            add_error(errors, path, f"unexpected text in answer heading on line {n}: {title}")
        if not ("indicative marking points" in name or name == "quick check answers"
                or name.endswith(" drill answers") or name == "file-operation check answers"):
            continue
        # A heading of the same or a higher rank closes the current <details>.
        end, depth, following = next(
            (item for item in headings[index + 1:] if item[1] <= level),
            (len(lines) + 1, 0, ""),
        )
        body = "\n".join(lines[n:end - 1])
        # Search indexes each heading down to H4 without its parent. A child
        # inside a closed disclosure must therefore identify itself as an answer.
        for child, rank, label in headings[index + 1:]:
            if child >= end:
                break
            if (rank <= 4 and "indicative marking points" not in label.casefold()
                    and not re.match(r"^Answer \([a-z]\)", label, re.I)):
                add_error(errors, path, f"searchable answer subheading on line {child}: {label}")
            if re.match(r"^Answer \([a-z]\)", label, re.I):
                caption = re.sub(r"\s+:id=[\w-]+$", "", label).replace("**", "").replace("`", "")
                caption = re.sub(r"\s+\[\d+\]$", "", caption)
                if re.search(r"\b\d+\b|[=<>\[\]]", caption):
                    add_error(errors, path, f"possible result in answer title on line {child}: {label}")
        if level not in (2, 3, 4) or not re.search(r"\w", re.sub(r"<[^>]+>", "", body)):
            add_error(errors, path, f"empty or unfolded answer on line {n}: {title}")
        if name.endswith(" drill answers") or name == "file-operation check answers":
            # A peer of the answer heading breaks the disclosure before the next unit.
            addressing = (name == "addressing transfer drill answers"
                          and following == "Worked Example 1 — Addressing and Memory Trace")
            if depth != 2 or not (following.endswith(" Drill") or addressing
                                  or following in {"Required Ideas and Exam Language", "Key exam terms",
                                                   "Efficient Pseudocode", "Java Testing Workshop",
                                                   "Stepwise Refinement", "Maintainable Programs"}):
                add_error(errors, path, f"drill answer interrupted by {following} on line {end}")
        if "indicative marking points" in name:
            closing_sections = {"Final Revision Checklist", "Topic Review Checklist", "Final Check", "Result Review"}
            next_question = re.match(r"Question (\d+)\b", following)
            current = re.match(r"Question (\d+)\b", title)
            if current and next_question and int(next_question[1]) == int(current[1]) + 1 and depth == 3:
                continue
            if (name.startswith("serial transmission") and following.startswith("Parallel transmission")
                    or name.startswith("parallel transmission") and following.startswith("2.1.5 ")):
                continue
            if depth and (depth != 2 or following not in closing_sections):
                add_error(errors, path, f"answer interrupted by {following} on line {end}")
        if name == "quick check answers" and following != "20-Mark Exam Practice":
            add_error(errors, path, f"quick check answers interrupted on line {end}")


def check_headings_and_fences(errors: list[str]) -> None:
    for path in sorted(CONTENT_PAGES):
        text = path.read_text(encoding="utf-8")
        headings, anchors, in_fence = markdown_outline(text)
        identifiers = Counter(heading_ids(headings).values())
        identifiers.update(anchors.values())
        for anchor, count in identifiers.items():
            if count > 1:
                add_error(errors, path, f"duplicate rendered id: #{anchor}")
        if path in EXPECTED_CHAPTERS or path in REVIEW_PAGES:
            check_answer_sections(errors, path, text, headings, anchors)
        if in_fence:
            add_error(errors, path, "unclosed fenced code block")

        h1_lines = [number for number, level, _ in headings if level == 1]
        if len(h1_lines) != 1:
            add_error(errors, path, f"expected exactly one H1, found {len(h1_lines)}")
        elif not headings or headings[0][1] != 1:
            add_error(errors, path, "the first heading must be the page H1")

        for (previous_line, previous, _), (number, level, _) in zip(headings, headings[1:]):
            if level > previous + 1:
                add_error(
                    errors,
                    path,
                    f"heading level jumps from H{previous} on line {previous_line} "
                    f"to H{level} on line {number}",
                )


def check_chapter_heading_numbering(errors: list[str]) -> None:
    artificial_h2 = re.compile(r"^## (\d+)\.\s+\S")
    three_part_h2 = re.compile(r"^## \d+\.\d+\.\d+\s+\S")
    numbered_h3 = re.compile(r"^### (\d+\.\d+)\s+\S")
    bare_section_reference = re.compile(
        r"\bSections? \d+(?:(?:\s+and\s+|[–-])\d+)*(?=\b)"
    )

    for path in sorted(EXPECTED_CHAPTERS):
        h2_titles: dict[str, int] = {}
        current_h2 = ""
        in_syllabus_map = False
        in_fence = False
        fence_type = ""

        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            stripped = line.lstrip()
            marker_match = re.match(r"(`{3,}|~{3,})", stripped)
            if marker_match:
                marker_type = marker_match.group(1)[0]
                if not in_fence:
                    in_fence = True
                    fence_type = marker_type
                elif marker_type == fence_type:
                    in_fence = False
                    fence_type = ""
                continue

            if in_fence:
                continue

            if line.startswith("## "):
                current_h2 = line[3:].strip()
                in_syllabus_map = current_h2 == "Syllabus Map"
                normalised = " ".join(current_h2.split()).casefold()
                if normalised in h2_titles:
                    add_error(
                        errors,
                        path,
                        f"duplicate H2 '{current_h2}' on lines "
                        f"{h2_titles[normalised]} and {number}",
                    )
                else:
                    h2_titles[normalised] = number

                if artificial_h2.match(line):
                    add_error(errors, path, f"artificial H2 page number on line {number}")
                if three_part_h2.match(line):
                    add_error(errors, path, f"three-part syllabus code must not be H2 on line {number}")
                continue

            h3_match = numbered_h3.match(line)
            if h3_match and not (
                path == ROOT / "as-9618" / "chapter-6.md"
                and current_h2 == "Syllabus Map"
                and h3_match.group(1) in {"6.1", "6.2"}
            ):
                add_error(errors, path, f"artificial two-part H3 page number on line {number}")

            if in_syllabus_map and bare_section_reference.search(line):
                add_error(
                    errors,
                    path,
                    f"Syllabus Map uses a bare page-section reference on line {number}",
                )


def resolve_reference(source: Path, reference: str) -> Path | None:
    reference = unquote(reference.strip().split()[0].strip("<>\"'"))
    if not reference or reference.startswith(("http://", "https://", "//", "mailto:", "tel:")):
        return None
    if reference.startswith("#/"):
        raw_route = reference[2:].split("?", 1)[0].split("#", 1)[0]
        route = raw_route.strip("/")
        if not route:
            return ROOT / "README.md"
        if raw_route.endswith("/"):
            return ROOT / route / "README.md"
        return ROOT / f"{route}.md"
    if reference.startswith("#"):
        return None
    if reference.startswith("/"):
        raw_route = reference.split("?", 1)[0].split("#", 1)[0]
        route = raw_route.strip("/")
        if not route:
            return ROOT / "README.md"
        if raw_route.endswith("/"):
            return ROOT / route / "README.md"
        return ROOT / f"{route}.md"

    target = reference.split("?", 1)[0].split("#", 1)[0]
    if not target:
        return None
    if target.startswith("assets/"):
        return (ROOT / target).resolve()
    return (source.parent / target).resolve()


def check_references(errors: list[str]) -> None:
    sources = sorted(ROOT.glob("*.md")) + sorted(ROOT.glob("*.html"))
    for course in COURSE_RANGES:
        sources.extend(sorted((ROOT / course).glob("*.md")))

    for source in sources:
        text = source.read_text(encoding="utf-8")
        references = MARKDOWN_REF_RE.findall(text) + HTML_REF_RE.findall(text)
        for reference in references:
            target = resolve_reference(source, reference)
            if target is not None and not target.exists():
                add_error(errors, source, f"missing local target for {reference!r}")


def local_targets(source: Path) -> set[Path]:
    text = source.read_text(encoding="utf-8")
    references = MARKDOWN_REF_RE.findall(text) + HTML_REF_RE.findall(text)
    return {
        target
        for reference in references
        if (target := resolve_reference(source, reference)) is not None
    }


def check_navigation(errors: list[str]) -> None:
    root_sources = [ROOT / "README.md", ROOT / "_coverpage.md", ROOT / "_sidebar.md"]
    for source in root_sources:
        targets = local_targets(source)
        missing_hubs = HUB_PAGES - targets
        if missing_hubs:
            add_error(errors, source, "root navigation must link all three course hubs")
        if any(target.name.startswith("chapter-") for target in targets):
            add_error(errors, source, "root navigation must not list individual chapters")
        if ROOT / "coverage.md" in targets:
            add_error(errors, source, "coverage.md is maintainer-only and must not be in student navigation")

    course_reviews = {
        "ig-0478": {
            IG_PAPER1_REVIEW_PAGE,
            IG_PAPER1_REVIEW_PAGE_2,
            IG_REVIEW_PAGE,
            IG_REVIEW_PAGE_2,
        },
        "as-9618": {
            AS_PAPER1_REVIEW_PAGE,
            AS_PAPER1_REVIEW_PAGE_2,
            AS_REVIEW_PAGE,
            AS_REVIEW_PAGE_2,
        },
        "a2-9618": {
            A2_PAPER3_REVIEW_PAGE,
            A2_PAPER3_REVIEW_PAGE_2,
            A2_REVIEW_PAGE,
            A2_REVIEW_PAGE_2,
        },
    }
    for course, numbers in COURSE_RANGES.items():
        expected_chapters = {ROOT / course / f"chapter-{number}.md" for number in numbers}
        expected = expected_chapters | course_reviews[course]
        for source in (ROOT / course / "README.md", ROOT / course / "_sidebar.md"):
            targets = local_targets(source)
            if not expected.issubset(targets):
                add_error(errors, source, "course hub/sidebar is missing chapter or review links")
            foreign = {
                target for target in targets
                if target.name.startswith("chapter-") and target.parent.name != course
            }
            if foreign:
                add_error(errors, source, "course navigation contains a chapter from another level")

        sidebar = ROOT / course / "_sidebar.md"
        sidebar_references = MARKDOWN_REF_RE.findall(sidebar.read_text(encoding="utf-8"))
        local_references = [
            reference for reference in sidebar_references
            if not reference.startswith(("http://", "https://", "//", "mailto:", "tel:"))
        ]
        if any(not reference.startswith("/") for reference in local_references):
            add_error(
                errors,
                sidebar,
                "course sidebar links must use explicit Docsify routes so the course prefix is preserved",
            )
        course_references = [
            reference for reference in local_references
            if "chapter-" in reference or "paper-" in reference
        ]
        if any(not reference.startswith(f"/{course}/") for reference in course_references):
            add_error(errors, sidebar, "course sidebar content links must retain the course route prefix")

    root_sidebar = (ROOT / "_sidebar.md").read_text(encoding="utf-8")
    if "chapter-" in root_sidebar:
        add_error(errors, ROOT / "_sidebar.md", "root sidebar must stay course-level")

    index = ROOT / "index.html"
    index_text = index.read_text(encoding="utf-8")
    submax_levels = re.findall(r"\bsubMaxLevel\s*:\s*(\d+)", index_text)
    if submax_levels != ["0"]:
        add_error(
            errors,
            index,
            "Docsify subMaxLevel must be explicitly set to 0 so course sidebars stay course-only",
        )
    paths = re.search(r"\bpaths:\s*\[([^]]*)\]", index_text)
    if not paths:
        add_error(errors, index, "search paths must be an explicit list")
        return
    routes = re.findall(r"""['"]([^'"]+)['"]""", paths[1])
    if len(routes) != len(CONTENT_PAGES) or "/" in routes:
        add_error(errors, index, "search must index each content route once and exclude the cover")
    for path in sorted(CONTENT_PAGES):
        if path in SHARED_PAGES:
            route = "/" + path.stem
        elif path.name == "README.md":
            route = "/" + path.parent.name + "/"
        else:
            route = "/" + relative(path)[:-3]
        if route not in routes:
            add_error(errors, index, f"explicit search paths missing {route}")


def check_marked_chapter_contracts(
    errors: list[str],
    phase_name: str,
    chapters: dict[Path, dict[str, object]],
) -> None:
    required_sections = [
        "Official Syllabus Checklist",
        "10-Mark Quick Check",
        "Quick Check Answers",
        "20-Mark Exam Practice",
        "Practice Indicative Marking Points",
        "Total: 10 marks",
        "Total: 20 marks",
    ]

    for path, requirements in chapters.items():
        text = path.read_text(encoding="utf-8")
        for section in required_sections:
            if section not in text:
                add_error(
                    errors,
                    path,
                    f"missing {phase_name} content contract: {section}",
                )

        worked_examples = len(
            re.findall(r"^## (?:\d+\. )?Worked Example", text, flags=re.MULTILINE)
        )
        required_examples = int(requirements["worked_examples"])
        if worked_examples < required_examples:
            add_error(
                errors,
                path,
                f"expected at least {required_examples} worked examples, "
                f"found {worked_examples}",
            )

        for topic in requirements["topics"]:
            if str(topic).casefold() not in text.casefold():
                add_error(errors, path, f"missing required syllabus evidence: {topic}")

        for label, expected_total in [
            ("10-Mark Quick Check", 10),
            ("20-Mark Exam Practice", 20),
        ]:
            heading_match = re.search(
                rf"^## {re.escape(label)}$",
                text,
                flags=re.MULTILINE,
            )
            total_marker = f"**Total: {expected_total} marks**"
            if heading_match is None:
                continue
            total_position = text.find(total_marker, heading_match.end())
            if total_position == -1:
                continue
            assessment_text = text[heading_match.end():total_position]
            actual_total = sum(
                int(mark) for mark in BOLD_MARK_RE.findall(assessment_text)
            )
            if actual_total != expected_total:
                add_error(
                    errors,
                    path,
                    f"{label} mark labels total {actual_total}, "
                    f"expected {expected_total}",
                )


def check_editorial_contracts(errors: list[str]) -> None:
    required_sections = [
        "Official Syllabus Checklist",
        "Core Knowledge",
        "Required Ideas and Exam Language",
        "Common Confusions",
        "Worked Examples",
        "10-Mark Quick Check",
        "Quick Check Answers",
        "20-Mark Exam Practice",
        "Final Revision Checklist",
    ]
    banned = [
        "Content Update Decision",
        "Keep and Strengthen",
        "Keep / Downweight / Delete",
        "Keep/Downweight/Delete",
        "Downweighted content",
        "Downweight warning",
        "Delete / Avoid",
        "Remove / Avoid",
        "Must-have keywords",
        "**Version:**",
        "Main audience:",
        "**Style:**",
        "regenerated version",
        "Ongoing Improvement Areas",
        "Maintenance Priorities",
        "structural/content/runtime checker",
        "current maturity",
        "旧版",
        "文件没有完整覆盖",
        "必须补回",
        "<font",
        "**Docsify:**",
        "Mark scheme style",
        "Mark scheme answer",
        "Mark scheme phrase",
        "Mark scheme wording",
        "Mark scheme keywords",
        "Mark scheme expansion",
        "Cambridge accepts",
        "Why it loses marks",
        "No marks / very weak",
    ]
    dated_editorial_patterns = [
        (
            r"^#{2,6}\s+.*\b20\d{2}(?:[–-]20\d{2})?\b.*"
            r"(?:style|trend|focus|warning|answer|clue|wording|justification|tip|features|phrase)",
            "dated editorial heading",
        ),
        (
            r"\b20\d{2}\s+Paper\s+[1-4]\s+(?:also\s+)?(?:asked|tested)\b",
            "dated past-paper commentary",
        ),
        (
            r"\b20\d{2}(?:[–-]20\d{2})?\s+mark schemes?\s+"
            r"(?:often\s+)?(?:award|reward)\b",
            "dated mark-scheme commentary",
        ),
    ]
    identities = {
        "ig-0478": ("# IGCSE 0478 Chapter", "0478 · 2026–2028 · Version 6"),
        "as-9618": ("# AS 9618 Chapter", f"9618 · 2027–2029 · Version {SYLLABUS_9618_VERSION}"),
        "a2-9618": ("# A2 9618 Chapter", f"9618 · 2027–2029 · Version {SYLLABUS_9618_VERSION}"),
    }
    for page in sorted(HUB_PAGES | REVIEW_PAGES | {ROOT / "syllabus-versions.md", ROOT / "coverage.md"}):
        if page.parent.name == "ig-0478":
            continue
        versions = re.findall(r"2027–2029(?:, | · | )V(?:ersion )?(\d+)", page.read_text(encoding="utf-8"))
        if set(versions) != {SYLLABUS_9618_VERSION}:
            add_error(errors, page, "missing or stale 9618 syllabus version")

    for path in sorted(EXPECTED_CHAPTERS):
        text = path.read_text(encoding="utf-8")
        h1_prefix, version = identities[path.parent.name]
        if not text.startswith(h1_prefix):
            add_error(errors, path, f"H1 must start with {h1_prefix!r}")
        if version not in text or "class=\"chapter-meta\"" not in text:
            add_error(errors, path, "missing course/Paper/syllabus-version metadata")
        for section in required_sections:
            if f"## {section}" not in text:
                add_error(errors, path, f"missing chapter contract section: {section}")
        for phrase in banned:
            if phrase.casefold() in text.casefold():
                add_error(errors, path, f"student page contains banned editorial text: {phrase}")
        for pattern, description in dated_editorial_patterns:
            if re.search(pattern, text, flags=re.IGNORECASE | re.MULTILINE):
                add_error(errors, path, f"student page contains {description}")
        for marks in (10, 20):
            if f"**Total: {marks} marks**" not in text:
                add_error(errors, path, f"missing explicit {marks}-mark assessment total")
        for number, line in enumerate(text.splitlines(), 1):
            if line.startswith("#") and re.search(r"[\u4e00-\u9fff]", line):
                add_error(errors, path, f"student heading must be English (line {number})")
            if re.search(r"[\u4e00-\u9fff]", line) and 'lang="zh-CN"' not in line:
                add_error(errors, path, f"Chinese support lacks lang attribute (line {number})")


def check_source_label_contracts(errors: list[str]) -> None:
    manifest = SOURCE_MANIFEST
    if not manifest.exists():
        add_error(errors, manifest, "missing source manifest")
        return

    manifest_lines = manifest.read_text(encoding="utf-8").splitlines()
    source_ids = {
        line.split(",", 1)[0]
        for line in manifest_lines[1:]
        if line.strip()
    }
    if not source_ids:
        add_error(errors, manifest, "source manifest has no source IDs")
        return

    taxonomy_page = ROOT / "syllabus-versions.md"
    risky_phrases = (
        "Cambridge accepts",
        "will not be awarded",
        "must mention",
        "always mention",
        "loses marks",
        "No marks / very weak",
        "Why it loses marks",
        "Mark scheme style",
        "Mark scheme answer",
        "Mark scheme phrase",
        "Mark scheme wording",
        "Mark scheme keywords",
        "Mark scheme expansion",
    )
    official_label = re.compile(
        r"\b(?:Official(?: MS)? wording|MS-aligned (?:explanation|answer))\b",
        flags=re.IGNORECASE,
    )
    examiner_imperative = re.compile(
        r"^\s*(?:(?:\d+\.|\([a-z]\)|\*\*\([a-z]\)\*\*)\s*)?"
        r"Award(?:\s+(?:up to|one|1|marks?|for))\b",
        flags=re.IGNORECASE,
    )

    for path in sorted(CONTENT_PAGES):
        text = path.read_text(encoding="utf-8")
        for number, line in enumerate(text.splitlines(), 1):
            if re.match(r"^#{1,6}\s+.*\bmark schemes?\b", line, flags=re.IGNORECASE):
                add_error(errors, path, f"official-looking mark-scheme heading (line {number})")
            if examiner_imperative.search(line):
                add_error(errors, path, f"examiner-style Award instruction (line {number})")
            if path != taxonomy_page:
                for phrase in risky_phrases:
                    if phrase.casefold() in line.casefold():
                        add_error(
                            errors,
                            path,
                            f"unsupported source/scoring phrase {phrase!r} (line {number})",
                        )
                if official_label.search(line) and not any(
                    source_id in line for source_id in source_ids
                ):
                    add_error(
                        errors,
                        path,
                        f"official/MS-aligned label lacks a registered source ID (line {number})",
                    )


def check_source_manifest(errors: list[str]) -> set[str]:
    if not SOURCE_MANIFEST.exists():
        add_error(errors, SOURCE_MANIFEST, "missing source manifest")
        return set()

    try:
        with SOURCE_MANIFEST.open(encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle)
            if reader.fieldnames != SOURCE_MANIFEST_COLUMNS:
                add_error(errors, SOURCE_MANIFEST, "source manifest columns do not match the locked schema")
                return set()
            rows = list(reader)
    except csv.Error as error:
        add_error(errors, SOURCE_MANIFEST, f"invalid source manifest CSV: {error}")
        return set()

    source_ids: set[str] = set()
    official_urls: set[str] = set()
    hashes: set[str] = set()
    for number, row in enumerate(rows, 2):
        source_id = row["source_id"].strip()
        if not re.fullmatch(r"(?:0478|9618)-[A-Z0-9-]+", source_id):
            add_error(errors, SOURCE_MANIFEST, f"invalid source ID on row {number}: {source_id or 'blank'}")
        if source_id in source_ids:
            add_error(errors, SOURCE_MANIFEST, f"duplicate source ID: {source_id}")
        source_ids.add(source_id)

        if row["syllabus_code"] not in {"0478", "9618"}:
            add_error(errors, SOURCE_MANIFEST, f"invalid syllabus code on row {number}")
        if source_id and not source_id.startswith(f"{row['syllabus_code']}-"):
            add_error(errors, SOURCE_MANIFEST, f"source ID/code mismatch on row {number}")
        if row["document_type"] not in {
            "syllabus",
            "syllabus_update",
            "pseudocode_guide",
            "mark_scheme",
            "examiner_report",
            "specimen_mark_scheme",
        } or not row["exam_cycle_or_series"].strip():
            add_error(errors, SOURCE_MANIFEST, f"missing document type or exam cycle on row {number}")

        official_url = row["official_url"].strip()
        if not official_url.startswith("https://www.cambridgeinternational.org/Images/"):
            add_error(errors, SOURCE_MANIFEST, f"non-official source URL on row {number}")
        if official_url in official_urls:
            add_error(errors, SOURCE_MANIFEST, f"duplicate official source URL on row {number}")
        official_urls.add(official_url)

        digest = row["sha256"].strip()
        if not re.fullmatch(r"[0-9a-f]{64}", digest):
            add_error(errors, SOURCE_MANIFEST, f"invalid SHA-256 on row {number}")
        if source_id == SYLLABUS_9618_ID and (
            row["version"] != SYLLABUS_9618_VERSION
            or row["exam_cycle_or_series"] != "2027-2029"
            or not official_url.endswith("/721397-2027-2029-syllabus.pdf")
            or digest != SYLLABUS_9618_SHA256
        ):
            add_error(errors, SOURCE_MANIFEST, "9618 syllabus identity does not match the reviewed PDF")
        if digest in hashes:
            add_error(errors, SOURCE_MANIFEST, f"duplicate source SHA-256 on row {number}")
        hashes.add(digest)

        if not re.fullmatch(r"20\d{2}-\d{2}-\d{2}", row["audited_at"].strip()):
            add_error(errors, SOURCE_MANIFEST, f"invalid audit date on row {number}")
        if row["authority_level"] not in {"current_authority", "supporting_public_sample"}:
            add_error(errors, SOURCE_MANIFEST, f"invalid authority level on row {number}")
        expected_authority = (
            "current_authority"
            if source_id in CURRENT_AUTHORITY_SOURCE_IDS
            else "supporting_public_sample"
        )
        if row["authority_level"] != expected_authority:
            add_error(errors, SOURCE_MANIFEST, f"source authority does not match its role on row {number}")
        if not row["scope"].strip() or not row["limitations"].strip():
            add_error(errors, SOURCE_MANIFEST, f"missing scope or limitations on row {number}")

    for source_id in sorted(REQUIRED_SOURCE_IDS - source_ids):
        add_error(errors, SOURCE_MANIFEST, f"missing registered source ID: {source_id}")

    repository_pdfs = [
        path for path in ROOT.rglob("*.pdf")
        if ".git" not in path.parts
    ]
    for path in repository_pdfs:
        add_error(errors, path, "official PDF must remain outside the repository; register its URL and hash instead")

    return source_ids


def check_mark_scheme_links(errors: list[str]) -> None:
    """Match the topic as well as the document and page of each subquestion."""
    def topic(name: str) -> str:
        return re.sub(r"[^a-z0-9]", "", name.lower())

    def subquestions(label: str) -> list[str]:
        return re.findall(r"\d+(?:\([a-z0-9]+\))*(?:–\([a-z0-9]+\))?", label.partition("Q")[2])

    audit = ROOT / "audit"
    corpus = {}
    for path in (audit / "ms-corpus-2023-2025.csv", audit / "ms-corpus-fallback.csv"):
        with path.open(encoding="utf-8", newline="") as stream:
            for row in csv.DictReader(stream):
                corpus[row["document_id"]] = row

    expected = Counter()
    for course in ("ig", "as", "a2"):
        path = audit / f"source-selection-{course}.csv"
        with path.open(encoding="utf-8", newline="") as stream:
            for number, row in enumerate(csv.DictReader(stream), 2):
                # Related examples can have page links without counting as direct evidence.
                locations = row["scope"].partition(" ms_locations=")[2]
                if not locations and row["selected"] not in ("yes", "true"):
                    continue
                if not row["ms_page"] and not row["question"]:
                    continue  # Supplementary technical sources
                chapter = row["chapter"]
                if chapter.isdecimal():
                    chapter = f"a2-9618/chapter-{chapter}.md"
                try:
                    doc = corpus[row["document_id"]]
                    base = doc["source_url"]
                    first = int(row["ms_page"])
                    parts = [q.strip() for q in row["question"].split(",")]
                    pages = json.loads(locations) if locations else dict.fromkeys(parts, first)
                    if (not isinstance(pages, dict) or list(pages) != parts or pages[parts[0]] != first
                            or row["ms_url"] != f"{base}#page={first}"
                            or any(type(p) is not int or not 1 <= p <= int(doc["pages"]) for p in pages.values())):
                        raise ValueError("inconsistent document, question or page")
                except (KeyError, TypeError, ValueError) as error:
                    add_error(errors, path, f"invalid MS location on row {number}: {error}")
                    continue
                for part, page in pages.items():
                    expected[chapter, topic(row["topic"]), part, f"{base}#page={page}"] += 1

    # Only the public related-question links have page-specific QP entries.
    expected_qp = Counter()
    with (audit / "ms-revision-a2.csv").open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            chapter = f"a2-9618/chapter-{row['chapter']}.md"
            for entry in row["source_links"].split(";"):
                match = re.search(r"(Q\S+) MS \S+ QP (https://\S+_qp_\d+\.pdf#page=\d+)", entry)
                if match:
                    for part in subquestions(match[1]):
                        expected_qp[chapter, topic(row["section"]), part, match[2]] += 1
    actual = Counter()
    actual_qp = Counter()
    for path in sorted(EXPECTED_CHAPTERS):
        section = ""
        for line in path.read_text(encoding="utf-8").splitlines():
            if HEADING_RE.match(line):
                section = topic(line)
            parts = []
            for label, url in re.findall(r"\[([^\]]+)\]\((https://[^)]*_(?:ms|qp)_[^)]*)\)", line):
                # A bare QP label covers the preceding MS entry. A split QP names its own parts.
                qp = "_qp_" in url
                if not qp or label != "QP":
                    parts = subquestions(label.removeprefix("QP "))
                if not parts:
                    add_error(errors, path, f"missing question number in source link: {label}")
                for part in parts:
                    (actual_qp if qp else actual)[relative(path), section, part, url] += 1
    for name, wanted, found in (("MS", expected, actual), ("QP", expected_qp, actual_qp)):
        for kind, difference in (("missing", wanted - found), ("unexpected", found - wanted)):
            for (chapter, section, part, url), count in difference.items():
                errors.append(f"{chapter}: {kind} {name} location Q{part} in {section} at {url} ({count}x)")


def check_semantic_audit_registers(errors: list[str], source_ids: set[str]) -> None:
    coverage_ids = [
        line.split("|")[1].strip()
        for line in (ROOT / "coverage.md").read_text(encoding="utf-8").splitlines()
        if re.match(r"^\| (?:IG|AS|A2)-", line)
    ]

    for course, (path, expected_count) in SEMANTIC_AUDIT_FILES.items():
        if not path.exists():
            add_error(errors, path, "missing semantic audit register")
            continue
        try:
            with path.open(encoding="utf-8", newline="") as handle:
                reader = csv.DictReader(handle)
                if reader.fieldnames != SEMANTIC_AUDIT_COLUMNS:
                    add_error(errors, path, "semantic audit columns do not match the locked schema")
                    continue
                rows = list(reader)
        except csv.Error as error:
            add_error(errors, path, f"invalid semantic audit CSV: {error}")
            continue

        expected_ids = [objective_id for objective_id in coverage_ids if objective_id.startswith(f"{course}-")]
        actual_ids = [row["objective_id"].strip() for row in rows]
        if len(rows) != expected_count:
            add_error(errors, path, f"semantic audit has {len(rows)} rows, expected {expected_count}")
        if actual_ids != expected_ids:
            add_error(errors, path, "semantic audit objective sequence does not match coverage.md")

        seen_ids: set[str] = set()
        for number, row in enumerate(rows, 2):
            objective_id = row["objective_id"].strip()
            if objective_id in seen_ids:
                add_error(errors, path, f"duplicate semantic audit objective ID: {objective_id}")
            seen_ids.add(objective_id)
            if row["initial_status"] not in ALLOWED_INITIAL_AUDIT_STATUSES:
                add_error(errors, path, f"invalid initial status on row {number}")
            if row["final_status"] != "verified":
                add_error(errors, path, f"final status must be verified on row {number}")

            row_sources = {
                source.strip()
                for source in row["official_source"].split(";")
                if source.strip()
            }
            if not row_sources:
                add_error(errors, path, f"missing official source on row {number}")
            for source_id in sorted(row_sources - source_ids):
                add_error(errors, path, f"unknown official source ID on row {number}: {source_id}")
            if not row["official_pages"].strip() or not row["audit_finding"].strip():
                add_error(errors, path, f"missing official pages or audit finding on row {number}")
            if not row["repair"].strip():
                add_error(errors, path, f"missing repair disposition on row {number}")
            if row["initial_status"] != "verified" and row["repair"].strip().casefold() == "none":
                add_error(errors, path, f"non-verified initial finding lacks a repair on row {number}")


def check_ao_totals(
    errors: list[str],
    path: Path,
    expected_ao1: int,
    expected_ao2: int,
    expected_ao3: int | None = None,
) -> None:
    text = path.read_text(encoding="utf-8")
    if expected_ao3 is None:
        total_row = rf"\| \*\*Total\*\* .*\| \*\*75\*\* \| \*\*{expected_ao1}\*\* \| \*\*{expected_ao2}\*\* \|"
    else:
        total_row = rf"\| \*\*Total\*\* .*\| \*\*75\*\* \| \*\*{expected_ao1}\*\* \| \*\*{expected_ao2}\*\* \| \*\*{expected_ao3}\*\* \|"
    if not re.search(total_row, text):
        add_error(errors, path, "assessment-objective totals do not match the approved allocation")

    expected = [expected_ao1, expected_ao2]
    if expected_ao3 is not None:
        expected.append(expected_ao3)
    totals = [0] * len(expected)
    headings = re.findall(r"^## Question \d+ .+?\[(\d+)\]", text, re.M)
    plan = text.partition("## Question ")[0]
    rows = re.findall(r"^\| (\d+) \|[^|]*\|(.+)\|$", plan, re.M)
    if len(rows) != len(headings) or not rows:
        add_error(errors, path, "expected one AO row per question")
    for i, ((number, cells), marks) in enumerate(zip(rows, headings), 1):
        fields = [cell.strip() for cell in cells.split("|")]
        if len(fields) != len(expected) + 1 or not all(cell.isdecimal() for cell in fields):
            add_error(errors, path, f"invalid AO cells in row {i}")
            continue
        score, *allocation = map(int, fields)
        if int(number) != i or score != int(marks) or sum(allocation) != score:
            add_error(errors, path, f"AO allocation disagrees with Question {i}")
        totals = [a + b for a, b in zip(totals, allocation)]
    if totals != expected:
        add_error(errors, path, "AO column sums disagree with approved totals")


def evidence_sections(path: Path) -> tuple[dict[str, str], dict[str, str]]:
    """Group teaching headings, numbered tasks and legacy answer links by rendered id."""
    text = path.read_text(encoding="utf-8")
    headings, anchors, _ = markdown_outline(text)
    ids = heading_ids(headings)
    lines = text.splitlines()
    sections, titles = {}, {}
    for i, (line, level, title) in enumerate(headings):
        key = title.casefold()
        titles[key] = ids[line] if key not in titles else ""  # Only unambiguous titles
        if not re.search(r"drill|quick check|file-operation check|exam practice|^question\b|indicative marking", key):
            continue
        # Stop a question before its child solution, even though both share a parent.
        end = next((n for n, depth, t in headings[i + 1:]
                    if depth <= level or t.lower().endswith(" answers")
                    or "indicative marking points" in t.lower()), len(lines) + 1)
        sections[ids[line]] = "\n".join(lines[line:end - 1])
    for n, alias in anchors.items():
        if "mark-scheme" in alias:
            target = next((slug for line, slug in ids.items() if line > n), "")
            sections[alias] = sections.get(target, "")
    return sections, titles


def check_practice_pair(question: str, answer: str, locators: str, sections: dict[str, str]) -> bool:
    """Resolve references inside one exact task/answer pair, including ranges and subparts."""
    prompt, scheme = sections.get(question, ""), sections.get(answer, "")
    if not prompt.strip() or not scheme.strip():
        return False
    qparts, aparts = dict(numbered_parts(prompt)), dict(numbered_parts(scheme))
    if question == "_10-mark-quick-check":
        kind, expected = "QC", "quick-check-answers"
    elif question == "_20-mark-exam-practice":
        kind, expected = "EP", "20-marks-practice-mark-scheme"
    elif question.endswith("-drill") or question == "file-operation-check":
        kind, expected = "TD", question + "-answers"
        if not qparts and not aparts and BOLD_MARK_RE.search(prompt):
            qparts, aparts = {1: prompt}, {1: scheme}  # single unnumbered task
    elif question == "question":
        kind, expected = "EP", "mark-scheme"
        qparts, aparts = {1: prompt}, {1: scheme}
    elif match := re.match(r"question-(\d+)\b(?!-(?:mark-scheme|indicative-marking-points))", question):
        number = int(match[1])
        if not re.fullmatch(rf"question-{number}-(?:mark-scheme|indicative-marking-points)(?:-\d+)?", answer):
            return False
        if locators == f"Q{number} (whole task)":
            return True
        if locators.startswith("EP"):
            kind, expected = "EP", answer
            qparts, aparts = {number: prompt}, {number: scheme}
        else:
            kind, expected = f"Q{number}.", answer
            if not aparts:  # Holistic or bullet rubric
                aparts = dict.fromkeys(qparts, scheme)
    else:
        return False
    if expected != answer:
        return False
    for item in locators.replace("–", "-").split(", "):
        part = re.fullmatch(re.escape(kind) + r"(\d+)(?:-(\d+))?(?:\(([a-z])(?:([,-])([a-z]))?\))?", item)
        if not part:
            return False
        first, last = int(part[1]), int(part[2] or part[1])
        if last < first or last > max(qparts, default=0):
            return False
        for n in range(first, last + 1):
            if n not in qparts or n not in aparts:
                return False
            if part[3]:
                letters = [part[3], part[5] or part[3]]
                if part[4] == "-":
                    letters = list(map(chr, range(ord(part[3]), ord(part[5]) + 1)))
                if not letters or any(f"({letter})" not in body
                                      for letter in letters for body in (qparts[n], aparts[n])):
                    return False
    return True



def check_syllabus_alignment_contracts(errors: list[str]) -> None:
    required_evidence = {
        ROOT / "ig-0478" / "chapter-3.md": [
            "**Optical mouse**",
            "#### Touchscreen types",
            "**Resistive**",
            "**Capacitive**",
            "**DLP projector**",
            "**LCD projector**",
            "**LCD screen**",
            "**LED screen**",
            "**3D printer**",
            "**Acoustic**",
            "**Magnetic field**",
            "### Required input and output devices",
            "Optical mouse →",
            "DLP / LCD projector →",
            "LCD / LED screen →",
        ],
        ROOT / "ig-0478" / "chapter-8.md": [
            "between `0` and `1` inclusive",
            "RAND(x)",
        ],
        ROOT / "ig-0478" / "chapter-7.md": [
            "### Abstraction",
            "Decomposition divides the problem",
            "one detail that can be removed by abstraction",
        ],
        ROOT / "ig-0478" / "chapter-9.md": [
            "### Validation in a database design",
            "State one suitable validation rule for `HourlyRate`",
        ],
        ROOT / "as-9618" / "chapter-3.md": [
            "##### Laser printer",
            "##### 3D printer",
            "##### Microphone",
            "##### Speaker",
            "##### Touchscreen",
            "##### Virtual reality headset",
            "### Magnetic hard disk",
            "### Optical storage",
            "### Solid-state storage / flash memory",
            "floating gate",
        ],
        ROOT / "as-9618" / "chapter-4.md": [
            "## Peripheral Ports",
            "| USB |",
            "| HDMI |",
            "| VGA |",
            "### Current example instruction set",
            "`LDM #n`",
            "`LDD address`",
            "`LDI address`",
            "`LDX address`",
            "`LDR #n`",
            "`MOV IX`",
            "`STO address`",
            "`ADD address` / `ADD #n`",
            "`SUB address` / `SUB #n`",
            "`INC register` / `DEC register`",
            "`JMP address`",
            "`CMP address` / `CMP #n`",
            "`CMI address`",
            "`JPE address`",
            "`JPN address`",
            "`IN`",
            "`OUT`",
            "`END`",
        ],
        ROOT / "as-9618" / "chapter-8.md": [
            "### Secondary key",
            "### Indexing",
            "does not have to contain unique values",
        ],
        ROOT / "a2-9618" / "chapter-19.md": [
            "A2 9618 · Papers 3–4",
            "**Paper 3 focus:**",
            "**Paper 4 focus:**",
            "Java console mode",
            "Pseudocode for binary search",
        ],
        ROOT / "a2-9618" / "chapter-20.md": [
            "A2 9618 · Papers 3–4",
            "## Low-Level Programming for Paper 3",
            "## Declarative Programming for Paper 3",
            "immediate",
            "direct",
            "indirect",
            "indexed",
            "relative",
            "LDM #n",
            "LDD address",
            "LDI address",
            "LDX address",
            "JPE",
            "FACT",
            "RULE",
            "GOAL",
            "Java console mode",
        ],
        AS_PAPER1_REVIEW_PAGE: [
            "star topology",
            "public and a private IP address",
            "program libraries",
            "encryption protects appointment data",
        ],
        AS_REVIEW_PAGE_2: [
            "ADT operations and array representation",
            "Trace these operations in order",
            "Count = 6` means full",
        ],
        IG_REVIEW_PAGE: ["Use pseudocode, Python, Visual Basic or Java"],
        IG_REVIEW_PAGE_2: ["Use pseudocode, Python, Visual Basic or Java"],
        A2_PAPER3_REVIEW_PAGE: [
            "BitTorrent distributes a file between peers",
            "lexical analysis, syntax analysis and code generation",
            "RULE priority(P) IF route(P,R) AND cleared(P,R)",
        ],
        A2_PAPER3_REVIEW_PAGE_2: [
            "Compare POP3 and IMAP",
            "reinforcement learning uses rewards and penalties",
            "Using `LDM`, `STO` and `JPE`",
            "JPE MATCH",
        ],
        A2_REVIEW_PAGE: [
            "Java console mode",
            "Complete every task in Java",
        ],
        A2_REVIEW_PAGE_2: [
            "Java console mode",
            "Complete every task in Java",
        ],
        ROOT / "exam-technique.md": [
            "## Examination Conditions",
            "IGCSE 0478 Papers 1 and 2 do not permit calculators",
            "9618 Papers 1, 2, 3 and 4 do not permit calculators",
        ],
        ROOT / "as-9618" / "README.md": [
            "721401-2027-2029-pseudocode-guide.pdf",
            "Pseudocode is compulsory for Paper 2",
        ],
        ROOT / "ig-0478" / "README.md": [
            "required pseudocode",
            "Python program-code practice",
        ],
        ROOT / "a2-9618" / "README.md": [
            "Pseudocode remains required",
            "Java console mode only",
        ],
        ROOT / "syllabus-versions.md": [
            "721401-2027-2029-pseudocode-guide.pdf",
            "RAND(x)",
            "RANDOM()",
            "every student learns pseudocode",
            "Java console mode only",
        ],
    }

    for path, evidence_items in required_evidence.items():
        text = path.read_text(encoding="utf-8")
        for evidence in evidence_items:
            if evidence not in text:
                add_error(errors, path, f"missing syllabus-alignment evidence: {evidence}")

    forbidden_evidence = {
        ROOT / "as-9618" / "chapter-4.md": ["JPZ", "| Logic / bitwise |"],
        AS_PAPER1_REVIEW_PAGE: [
            "packet switching allows a file",
            "purpose of a MAC address",
            "linker and a loader",
            "asymmetric encryption can establish",
        ],
        AS_REVIEW_PAGE_2: [
            "Write pseudocode for `Enqueue",
            "FUNCTION Enqueue",
            "Write pseudocode for `Dequeue",
            "FUNCTION Dequeue",
        ],
        A2_PAPER3_REVIEW_PAGE: [
            "bit streaming and why buffering",
            "compiler, linker and loader",
        ],
        A2_PAPER3_REVIEW_PAGE_2: [
            "buffering may be needed at the receiver",
            "training data, validation data and test data",
            "Distinguish syntax, logic and runtime errors",
        ],
        A2_REVIEW_PAGE: ["```python", "Python 3 console mode"],
        A2_REVIEW_PAGE_2: ["```python", "Python 3 console mode"],
        ROOT / "a2-9618" / "chapter-19.md": ["```python", "Python 3"],
        ROOT / "a2-9618" / "chapter-20.md": ["```python", "Python 3"],
    }

    for path, forbidden_items in forbidden_evidence.items():
        text = path.read_text(encoding="utf-8")
        for forbidden in forbidden_items:
            if forbidden.casefold() in text.casefold():
                add_error(errors, path, f"contains out-of-scope syllabus evidence: {forbidden}")

    # A2-19.1-04d: links, source annotations and the lookup listing survive
    # even if the explanation of the ADT has been replaced by a placeholder.
    chapter = ROOT / "a2-9618" / "chapter-19.md"
    section = chapter.read_text(encoding="utf-8").partition("### Dictionary ADT\n")[2]
    prose = re.split(r"^(?:#{1,3} |```|~~~)", section, maxsplit=1, flags=re.M)[0]
    prose = re.sub(r"^Sources?:.*$", "", prose, flags=re.M | re.I)
    for concept, pattern in (
        ("unique keys", r"\b(?:unique|distinct)\s+keys?\b|\bkeys?\s+(?:are|must be)\s+unique\b"),
        ("values", r"\bvalues?\b"),
        ("insertion", r"\b(?:insert\w*|add\w*|put)\b"),
        ("lookup", r"\b(?:find|look[ -]?up|search\w*|retrieve|get)\b"),
        ("deletion", r"\b(?:delet\w*|remov\w*)\b"),
        ("representation", r"\b(?:arrays?|trees?|hash tables?|hashing)\b"),
    ):
        if not re.search(pattern, prose, re.I):
            add_error(errors, chapter, f"dictionary explanation missing {concept}")

    for review_page in sorted(REVIEW_PAGES):
        if "Do not use a calculator." not in review_page.read_text(encoding="utf-8"):
            add_error(errors, review_page, "full-paper instructions must prohibit calculators")

    for practical_page in (A2_REVIEW_PAGE, A2_REVIEW_PAGE_2):
        if "without internet or email access" not in practical_page.read_text(encoding="utf-8"):
            add_error(errors, practical_page, "Paper 4 instructions must require an offline computer")

    coverage = ROOT / "coverage.md"
    coverage_text = coverage.read_text(encoding="utf-8")
    required_header = (
        "| ID | Requirement paraphrase | Teaching evidence | "
        "Practice evidence | Status |"
    )
    if required_header not in coverage_text:
        add_error(errors, coverage, "alignment register must use the required evidence columns")

    anchor_cache: dict[Path, set[str]] = {}
    evidence = {p: evidence_sections(p) for p in EXPECTED_CHAPTERS | REVIEW_PAGES}

    def validate_evidence_link(
        objective_id: str,
        field_name: str,
        reference: str,
    ) -> Path | None:
        target = resolve_reference(coverage, reference)
        if target is None or not target.exists():
            add_error(
                errors,
                coverage,
                f"{objective_id} has missing {field_name} target: {reference}",
            )
            return None
        try:
            target.relative_to(ROOT)
        except ValueError:
            add_error(
                errors,
                coverage,
                f"{objective_id} has out-of-repository {field_name} target: {reference}",
            )
            return None
        fragment = unquote(reference.split("#", 1)[1]) if "#" in reference else ""
        if not fragment:
            add_error(
                errors,
                coverage,
                f"{objective_id} {field_name} evidence must include a heading anchor",
            )
            return target
        if target not in anchor_cache:
            anchor_cache[target] = docsify_ids(target.read_text(encoding="utf-8"))
        if fragment not in anchor_cache[target]:
            add_error(
                errors,
                coverage,
                f"{objective_id} has stale {field_name} anchor: {reference}",
            )
        return target

    # These objectives need distinct evidence which cannot be inferred from
    # the existence of another valid link on the same page.
    required_teaching = {
        "IG-3.2-01": "ig-0478/chapter-3.md#_321-input-and-output-devices",
        "IG-8.3-02c": "ig-0478/chapter-8.md#read-lines-until-end-of-file",
        "AS-1.1-02": "as-9618/chapter-1.md#one39s-complement-and-two39s-complement",
        "AS-11.2-02": "as-9618/chapter-11.md#iteration-and-loop-choice",
        "A2-19.1-04d": "a2-9618/chapter-19.md#dictionary-adt",
    }
    required_tasks = {
        "IG-1.1-01": {("ig-0478/chapter-1.md#_10-mark-quick-check", "QC1")},
        "IG-4.1-04": {("ig-0478/chapter-4.md#_10-mark-quick-check", "QC6")},
        "IG-8.2-02": {("ig-0478/chapter-8.md#targeted-syllabus-drill", "TD7")},
        "AS-11.2-01d": {("as-9618/chapter-9.md#_20-mark-exam-practice", "EP4")},
        "AS-11.2-01e": {("as-9618/chapter-11.md#_20-mark-exam-practice", "EP4")},
        "A2-17.1-01": {("a2-9618/paper-3-review.md#question-5-security-9", "Q5.1")},
        "AS-6.1-06": {("as-9618/chapter-6.md#question-2-validation-and-verification-10", "EP2(d)")},
        "AS-8.3-02": {("as-9618/chapter-8.md#targeted-syllabus-drill", "TD4–5")},
        "AS-8.3-05": {("as-9618/chapter-8.md#targeted-syllabus-drill", "TD4, TD6")},
        "A2-13.2-03": {
            ("a2-9618/chapter-13.md#ordered-file-processing-drill", "TD1–3"),
            ("a2-9618/chapter-13.md#class-object-and-hashing-methods-drill", "TD2"),
        },
        "A2-19.1-03i": {("a2-9618/paper-3-review-2.md#question-7-choosing-algorithms-9", "Q7.1–2")},
    }
    rows: list[tuple[str, str, str, str, str]] = []
    for line in coverage_text.splitlines():
        if not re.match(r"^\| (?:IG|AS|A2)-", line):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) != 5:
            add_error(errors, coverage, f"malformed alignment row: {line}")
            continue
        rows.append((cells[0], cells[1], cells[2], cells[3], cells[4]))

    seen_ids: set[str] = set()
    imprecise_practice_ids: list[str] = []
    link_pattern = re.compile(r"\[[^]]+\]\(([^)]+)\)")
    precise_locator_pattern = re.compile(
        r"— (?:Q\d+\.\d+(?:[–-]\d+)?|Q\d+ \(whole task\)|"
        r"QC\d+(?:[–-]\d+)?|EP\d+(?:\([a-z](?:[–-][a-z])?\))?|"
        r"TD\d+(?:[–-]\d+)?(?:\([a-z](?:[–-][a-z])?\))?)"
    )
    for objective_id, requirement, teaching, practice, status in rows:
        if not re.fullmatch(r"(?:IG|AS|A2)-\d+(?:\.\d+)?-\d{2}[a-z]?", objective_id):
            add_error(errors, coverage, f"invalid syllabus objective ID format: {objective_id}")
        if objective_id in seen_ids:
            add_error(errors, coverage, f"duplicate syllabus objective ID: {objective_id}")
        seen_ids.add(objective_id)
        if objective_id not in EXPECTED_SYLLABUS_OBJECTIVE_IDS:
            add_error(errors, coverage, f"unknown syllabus objective ID: {objective_id}")
        if not requirement or requirement.casefold().startswith("objective "):
            add_error(errors, coverage, f"{objective_id} lacks a substantive paraphrase")
        missing_requirement_terms = [
            term
            for term in OBJECTIVE_REQUIREMENT_TERMS.get(objective_id, ())
            if term.casefold() not in requirement.casefold()
        ]
        if missing_requirement_terms:
            add_error(
                errors,
                coverage,
                f"{objective_id} omits reviewed Notes-and-guidance scope: "
                + ", ".join(missing_requirement_terms),
            )
        if status != "covered":
            add_error(errors, coverage, f"syllabus objective is not covered: {objective_id}")

        teaching_links = link_pattern.findall(teaching)
        practice_links = link_pattern.findall(practice)
        if not teaching_links:
            add_error(errors, coverage, f"{objective_id} lacks linked teaching evidence")
        if len(practice_links) < 2 or not precise_locator_pattern.search(practice):
            add_error(
                errors,
                coverage,
                f"{objective_id} practice evidence must name a question and its answers",
            )
        if not precise_locator_pattern.search(practice):
            imprecise_practice_ids.append(objective_id)
        for label, reference in re.findall(r"\[([^]]+)\]\(([^)]+)\)", teaching):
            target = validate_evidence_link(objective_id, "teaching", reference)
            if target in evidence:
                _, titles = evidence[target]
                expected = titles.get(label.casefold())
                if expected and expected != reference.partition("#")[2]:
                    add_error(errors, coverage, f"{objective_id} teaching label {label} points to a different heading")

        pairs = re.findall(r"\]\(([^)]+)\) — ([^;]+)", practice)
        required = required_teaching.get(objective_id)
        if required and required not in teaching_links:
            add_error(errors, coverage, f"{objective_id} missing reviewed teaching target: {required}")
        for reference, tasks in sorted(required_tasks.get(objective_id, set()).difference(pairs[::2])):
            add_error(errors, coverage, f"{objective_id} missing reviewed task: {reference} — {tasks}")
        for reference in practice_links:
            validate_evidence_link(objective_id, "practice", reference)
        if len(pairs) != len(practice_links) or len(pairs) % 2:
            add_error(errors, coverage, f"{objective_id} practice evidence must name a question and its answers")
            continue
        for (question, locators), (answer, answer_locators) in zip(pairs[::2], pairs[1::2]):
            filename, _, heading = question.partition("#")
            other, _, scheme = answer.partition("#")
            path = ROOT / filename
            if (filename != other or path not in evidence or locators != answer_locators
                    or not check_practice_pair(heading, scheme, locators, evidence[path][0])):
                add_error(errors, coverage, f"{objective_id} invalid question/answer pair for {locators}: {question}")

    missing_ids = EXPECTED_SYLLABUS_OBJECTIVE_IDS - seen_ids
    for objective_id in sorted(missing_ids):
        add_error(errors, coverage, f"missing syllabus objective ID: {objective_id}")
    if imprecise_practice_ids:
        sample = ", ".join(imprecise_practice_ids[:5])
        add_error(
            errors,
            coverage,
            f"{len(imprecise_practice_ids)} objectives lack exact question-subpart evidence "
            f"(examples: {sample})",
        )


def check_diagnostic_examples(errors: list[str]) -> None:
    """Check the published data and reference outputs, not students' wording."""
    binary_page = ROOT / "ig-0478" / "chapter-1.md"
    binary = binary_page.read_text(encoding="utf-8")
    prompt = re.search(r"16-bit binary integer `([01]{16})`.*?convert denary `(\d+)`", binary)
    if (not prompt or f"`{prompt[1]} = {int(prompt[1], 2)}`" not in binary
            or f"`{prompt[2]} = {int(prompt[2]):016b}`" not in binary):
        add_error(errors, binary_page, "incorrect 16-bit conversion in the targeted drill")

    as_scheme = AS_REVIEW_PAGE_2.read_text(encoding="utf-8").partition("## Indicative Marking Points")[2]
    refinement = as_scheme.partition("### Question 2 ")[2].partition("### Question 3 ")[0]
    sample = refinement.partition("```text")[2].partition("```")[0].casefold()
    if not re.search(r"if it is from -30(?:\.0+)? to 50(?:\.0+)? inclusive\b", sample):
        add_error(errors, AS_REVIEW_PAGE_2, "temperature example must include both endpoints")
    # The final decision must report the count once on each execution path.
    tail = sample.rpartition("endwhile")[2]
    prefix, decision, branches = tail.partition("if count is greater than zero")
    positive, otherwise, empty = branches.partition("else")
    empty, end, suffix = empty.partition("endif")

    def output_lines(block: str) -> list[str]:
        return [line.strip() for line in block.splitlines() if line.strip()]

    if (not decision or not otherwise or not end or suffix.strip()
            or output_lines(prefix + positive) != ["output count", "output total divided by count"]
            or output_lines(prefix + empty) != ["output count", 'output "no valid data"']):
        add_error(errors, AS_REVIEW_PAGE_2, "temperature example must output count, even for no data")

    paper, _, scheme = IG_REVIEW_PAGE_2.read_text(encoding="utf-8").partition("## Indicative Marking Points")
    question = paper.partition("## Question 5 ")[2].partition("## Question 6 ")[0]
    answer = scheme.partition("### Question 5 ")[2].partition("### Question 6 ")[0]
    if "W = (A NAND B) AND (C OR NOT A)" not in question:
        add_error(errors, IG_REVIEW_PAGE_2, "review the warning circuit model when changing its expression")
        return
    row = r"^[ \t]*\| *([01]) *\| *([01]) *\| *([01]) *\| *"
    inputs = re.findall(row + r"\| *$", question, re.M)
    outputs = re.findall(row + r"([01]) *\| *$", answer, re.M)
    expected = []
    # Removing a gate or changing the gate type must change at least one output.
    detected = set()
    for bits in inputs:
        a, b, c = (bit == "1" for bit in bits)
        nand, rhs = not (a and b), c or not a
        w = nand and rhs
        expected.append((*bits, str(int(w))))
        variants = {
            "bypass NAND": rhs, "omit OR": nand, "AND for NAND": a and b and rhs,
            "AND for OR": nand and c and not a, "omit NOT": nand and (c or a),
            "omit C": nand and not a, "XOR for OR": nand and (c != (not a)),
            "NOT B for NAND": not b and rhs,
        }
        detected.update(name for name, result in variants.items() if result != w)
    if len(set(inputs)) != 4 or len(inputs) != 4 or outputs != expected:
        add_error(errors, IG_REVIEW_PAGE_2, "warning circuit needs four distinct inputs and matching answers")
    elif missing := variants.keys() - detected:
        add_error(errors, IG_REVIEW_PAGE_2, "warning circuit cannot distinguish: " + ", ".join(sorted(missing)))
    # The four marked rows alone cannot also detect a missing NOT A branch.
    diagnostic = re.search(r"unmarked.*?`ABC = ([01]{3})`", question)
    if (not diagnostic or diagnostic[1] not in {"000", "010"}
            or f"`ABC = {diagnostic[1]}` gives `W = 1`" not in answer):
        add_error(errors, IG_REVIEW_PAGE_2, "missing unmarked NOT A diagnostic or incorrect output")


def check_mixed_review(
    errors: list[str],
    review_page: Path,
    expected_questions: int,
    required_evidence: list[str],
) -> None:
    review_text = review_page.read_text(encoding="utf-8")
    question_matches = list(
        re.finditer(
            r"^## Question (\d+) .+ \[(\d+)\]$",
            review_text,
            flags=re.MULTILINE,
        )
    )
    question_headings = [match.group(0) for match in question_matches]
    answer_numbers = re.findall(
        r"^### Question (\d+) Indicative Marking Points\b",
        review_text,
        flags=re.MULTILINE,
    )
    expected_numbers = [str(number) for number in range(1, expected_questions + 1)]
    actual_numbers = [match.group(1) for match in question_matches]
    if len(question_headings) != expected_questions or actual_numbers != expected_numbers:
        add_error(
            errors,
            review_page,
            f"expected questions {', '.join(expected_numbers)}, "
            f"found {', '.join(actual_numbers) or 'none'}",
        )
    if answer_numbers != expected_numbers:
        add_error(
            errors,
            review_page,
            f"expected indicative marking points for questions {', '.join(expected_numbers)}, "
            f"found {', '.join(answer_numbers) or 'none'}",
        )

    if len(question_matches) == expected_questions:
        heading_total = sum(int(match.group(2)) for match in question_matches)
        if heading_total != 75:
            add_error(
                errors,
                review_page,
                f"question heading marks total {heading_total}, expected 75",
            )

        answer_section_start = review_text.find("\n## Indicative Marking Points")
        if answer_section_start == -1:
            add_error(errors, review_page, "missing Indicative Marking Points section")
        for index, match in enumerate(question_matches):
            if answer_section_start == -1:
                break
            next_start = (
                question_matches[index + 1].start()
                if index + 1 < len(question_matches)
                else answer_section_start
            )
            question_text = review_text[match.end():next_start]
            labelled_total = sum(
                int(mark) for mark in BOLD_MARK_RE.findall(question_text)
            )
            expected_total = int(match.group(2))
            if labelled_total != expected_total:
                add_error(
                    errors,
                    review_page,
                    f"Question {match.group(1)} mark labels total "
                    f"{labelled_total}, expected {expected_total}",
                )

    for evidence in required_evidence:
        if evidence not in review_text:
            add_error(errors, review_page, f"missing review contract: {evidence}")


def extract_review_questions(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    answer_section = re.search(
        r"^## Indicative Marking Points\s*$",
        text,
        flags=re.MULTILINE,
    )
    question_text = text[: answer_section.start()] if answer_section else text
    matches = list(re.finditer(r"^## Question \d+[^\n]*$", question_text, flags=re.MULTILINE))

    return [
        question_text[
            match.end() : matches[index + 1].start()
            if index + 1 < len(matches)
            else len(question_text)
        ]
        for index, match in enumerate(matches)
    ]


def normalise_question(text: str) -> str:
    return " ".join(re.findall(r"[a-z0-9]+", text.lower()))


def check_review_independence(
    errors: list[str],
    first_set: Path,
    second_set: Path,
    maximum_similarity: float = 0.65,
) -> None:
    first_questions = extract_review_questions(first_set)
    second_questions = extract_review_questions(second_set)

    for first_index, first_question in enumerate(first_questions, 1):
        for second_index, second_question in enumerate(second_questions, 1):
            similarity = SequenceMatcher(
                None,
                normalise_question(first_question),
                normalise_question(second_question),
            ).ratio()
            if similarity >= maximum_similarity:
                add_error(
                    errors,
                    second_set,
                    f"Question {second_index} is too similar to Set A Question "
                    f"{first_index} ({similarity:.0%}; limit {maximum_similarity:.0%})",
                )


def compact_answer_list(line: str) -> tuple[str, ...]:
    """Recognise lists with one short response per mark, optionally labelled."""
    marks = BOLD_MARK_RE.findall(line)
    if not marks:
        return ()
    text = BOLD_MARK_RE.sub("", line).strip().rstrip(".")
    parts = re.split(r"[;,]|\.\s+", text)
    if not 2 <= len(parts) == int(marks[-1]):
        return ()
    words = []
    for part in parts:
        # "Equipment fault: corrective" and "corrective for the fault".
        name = part.rpartition(":")[-1].strip().casefold().partition(" for ")[0]
        terms = re.findall(r"[a-z]+", name)
        if not 1 <= len(terms) <= 3:
            return ()
        words.append(" ".join(terms))
    return tuple(words)


def pseudocode_shape(code: str, java: bool = False) -> tuple[str, ...]:
    """Ignore variable spelling and bounds, but preserve data flow and operators."""
    code = re.sub(r"//.*", "", code.upper())
    code = re.sub(r'"[^"\n]+\.TXT"', '"FILE"', code)
    tokens = re.findall(r'"[^"\n]*"|[A-Z_]\w*|\d+(?:\.\d+)?|<-|<=|>=|<>|\S', code)
    if len(tokens) < 30 or not (java or {"FOR", "REPEAT", "WHILE"}.intersection(tokens)):
        return ()
    keywords = set(("DECLARE CONSTANT ARRAY OF INTEGER REAL BOOLEAN STRING CHAR TRUE FALSE "
                    "FOR TO STEP NEXT REPEAT UNTIL WHILE DO ENDWHILE IF THEN ELSE ENDIF "
                    "FUNCTION RETURNS RETURN ENDFUNCTION PROCEDURE ENDPROCEDURE CALL "
                    "INPUT OUTPUT OR AND NOT MOD DIV OPENFILE CLOSEFILE READFILE WRITEFILE "
                    "READ WRITE APPEND EOF").split())
    if java:
        keywords.update("CLASS PUBLIC PRIVATE PROTECTED STATIC VOID NEW NULL TRY CATCH THROW "
                        "THROWS FINAL EXTENDS IMPLEMENTS THIS SUPER INT DOUBLE LONG BREAK".split())
    names = {}
    result = []
    for token in tokens:
        if token.isidentifier() and token not in keywords:
            token = names.setdefault(token, f"v{len(names)}")
        elif token.isdecimal() and int(token) > 1:
            token = "N"
        result.append(token)
    return tuple(result)


def similar_programs(sample: tuple[str, ...], answer: tuple[str, ...]) -> bool:
    if sample[:len(answer)] == answer:
        return True
    if min(len(answer), len(sample)) < 0.9 * max(len(answer), len(sample)):
        return False

    # Declaration order changes every subsequent local-variable number. For
    # review leads only, compare operations independently of these numbers.
    def operations(tokens: tuple[str, ...]) -> list[str]:
        return ["var" if token.startswith("v") else token for token in tokens]

    compare = SequenceMatcher(None, operations(sample), operations(answer), autojunk=False)
    return compare.quick_ratio() >= 0.9 and compare.ratio() >= 0.9


def rule_shapes(body: str):
    """Normalise complete declarative examples in blocks or inline marking points."""
    statement = r"(?:FACT|RULE|GOAL) \w+\([^()\n]*\)(?: (?:IF|AND|OR) \w+\([^()\n]*\))*"
    group = []
    for match in re.finditer(statement, body):
        if match[0].startswith("FACT ") and any(s.startswith("RULE ") for s in group):
            group.clear()
        group.append(match[0])
        if not match[0].startswith("GOAL "):
            continue
        if group[0].startswith("FACT ") and any(s.startswith("RULE ") for s in group):
            names = {}
            tokens = re.findall(r"\w+|[(),]", " ".join(group))
            yield tuple(token if token in {"FACT", "RULE", "GOAL", "IF", "AND", "OR", "(", ")", ","}
                        else names.setdefault(token, len(names)) for token in tokens)
        group.clear()


def check_answer_reuse() -> list[str]:
    """Return review leads only. Similar methods can be pedagogically intentional."""
    warnings = []
    lists, programs, matches = {}, {}, {}
    examples = {}
    rules = {}
    classes = {}
    for path in sorted(EXPECTED_CHAPTERS | REVIEW_PAGES):
        text = path.read_text(encoding="utf-8")
        course = path.parent
        paper = path.name.partition("-review")[0]
        tables = {}
        for section in re.finditer(r"^#{2,4} ([^\n]+)\n(.*?)(?=^#{2,4} |\Z)", text, re.M | re.S):
            title, body = section.groups()
            line = text.count("\n", 0, section.start(2)) + 1
            # Compare complete three-input truth tables, never header/column names alone.
            if title.startswith("Worked Example ") or title == "20-Mark Exam Practice":
                for table in re.finditer(r"(?:^[ \t]*\|(?:[ \t]*[01][ \t]*\|){4}[ \t]*\n){8}", body, re.M):
                    rows = tuple(sorted(re.sub(r"[^01]", "", row) for row in table[0].splitlines()))
                    row_line = line + body.count("\n", 0, table.start())
                    if len({row[:3] for row in rows}) != 8:
                        continue
                    if title.startswith("Worked Example "):
                        tables[rows] = row_line
                    elif rows in tables:
                        warnings.append(f"repeated truth table: {relative(path)}:{tables[rows]} and {row_line}")
            example = title.startswith("Worked Example ") or title.endswith("Drill Answers")
            scheme = "indicative marking points" in title.casefold()
            if "GOAL " in body:
                for shape in rule_shapes(body):
                    key = (course, shape)
                    if path in EXPECTED_CHAPTERS:
                        rules[key] = (path, line)
                    elif scheme and key in rules:
                        source, pos = rules[key]
                        warnings.append(f"declarative example reused: {relative(source)}:{pos} "
                                        f"and {relative(path)}:{line}")
            if not example and not scheme and not (path in EXPECTED_CHAPTERS and "```java" in body):
                continue

            previous, first, previous_line = 0, (), 0
            for item in re.finditer(r"^(\d+)\.[ \t]*([^\n]*)", body, re.M):
                index = int(item[1])
                second = compact_answer_list(item[2])
                # Two consecutive marked parts and at least five ordered answers.
                chain = first + second
                if index == previous + 1 and first and second and len(chain) >= 5 and len(set(chain)) >= 4:
                    other = lists.setdefault((course, paper, first, second), (path, previous_line))
                    if other[0] != path:
                        warnings.append(f"repeated ordered answers ({len(chain)} marks): "
                                        f"{relative(other[0])}:{other[1]} and {relative(path)}:{previous_line}")
                previous, first, previous_line = index, second, line + body.count("\n", 0, item.start())

            for block in re.finditer(r"^[ \t]*```(text|pseudocode|java)[ \t]*\n(.*?)^[ \t]*```[ \t]*$", body, re.M | re.S):
                java = block[1] == "java"
                if not (java or example or scheme):
                    continue
                shape = pseudocode_shape(block[2], java)
                if not shape:
                    continue
                start = line + body.count("\n", 0, block.start(2))
                if java:
                    # A paper wraps several ADTs and a test harness in one class.
                    # Compare individual nested classes at their own indentation.
                    for nested in re.finditer(r"^([ \t]+)static class \w+[^\n]*\{.*?^\1\}", block[2], re.M | re.S):
                        component = pseudocode_shape(nested[0], java=True)
                        if len(component) < 90:
                            continue
                        at = start + block[2].count("\n", 0, nested.start())
                        if path in EXPECTED_CHAPTERS:
                            classes.setdefault(course, []).append((component, path, at))
                        else:
                            for sample, source, pos in classes.get(course, []):
                                if similar_programs(sample, component):
                                    warnings.append(f"nested Java class reused: {relative(source)}:{pos} "
                                                    f"and {relative(path)}:{at}")
                # A complete paper solution may be a worked example minus a trailing check.
                if len(shape) >= 45:
                    group = examples.setdefault((course, java), [])
                    if example or (java and path in EXPECTED_CHAPTERS):
                        group.append((shape, path, start))
                    elif path in REVIEW_PAGES:
                        for sample, source, pos in group:
                            if similar_programs(sample, shape):
                                warnings.append(f"worked example reused: {relative(source)}:{pos} "
                                                f"and {relative(path)}:{start}")
                if example:
                    continue
                others = programs.setdefault((course, shape), {})
                for other, pos in others.items():
                    if other != path and (path in REVIEW_PAGES or other in REVIEW_PAGES):
                        matches.setdefault((other, path), {})[shape] = (pos, start)
                others[path] = start
    for (a, b), blocks in matches.items():
        if len(blocks) >= 2:  # One common algorithm is not enough.
            left, right = zip(*blocks.values())
            warnings.append(f"repeated pseudocode ({len(blocks)} different blocks): "
                            f"{relative(a)}:{','.join(map(str, left))} and {relative(b)}:{','.join(map(str, right))}")
    return warnings


def code_blocks(text: str, language: str) -> list[str]:
    """Include fenced examples indented inside numbered Markdown answers."""
    pattern = re.compile(
        rf"^[ \t]*```{re.escape(language)}[ \t]*\n(.*?)^[ \t]*```[ \t]*$",
        flags=re.MULTILINE | re.DOTALL,
    )
    return [textwrap.dedent(code) for code in pattern.findall(text)]


def check_java_code_blocks(errors: list[str]) -> None:
    javac = shutil.which("javac")
    java = shutil.which("java")
    if javac is None or java is None:
        errors.append("Java validation requires both javac and java on PATH")
        return

    for path in sorted(CONTENT_PAGES):
        source_text = path.read_text(encoding="utf-8")
        blocks = code_blocks(source_text, "java")
        if path in set(PHASE4_CHAPTERS) | {A2_REVIEW_PAGE, A2_REVIEW_PAGE_2} and not blocks:
            add_error(errors, path, "expected at least one fenced Java code block")
        for block_number, code in enumerate(blocks, 1):
            with tempfile.TemporaryDirectory(prefix="cs-check-java-") as temp_name:
                temp = Path(temp_name)
                classes = re.findall(r"^(?:public +)?(?:final +)?class +(\w+)", code, re.MULTILINE)
                if not classes:
                    add_error(errors, path, f"Java block {block_number} needs a standalone class")
                    continue
                source = temp / (classes[0] + ".java")
                source.write_text(code, encoding="utf-8")
                try:
                    result = subprocess.run(
                        [javac, "--release", "17", "-encoding", "UTF-8", "-d", str(temp), str(source)],
                        cwd=temp, capture_output=True, text=True, timeout=20, check=False,
                    )
                    if result.returncode != 0:
                        add_error(errors, path, f"Java block {block_number} failed to compile: "
                                  + (result.stderr or result.stdout).strip())
                        continue
                    if re.search(r"public\s+static\s+void\s+main\s*\(", code):
                        result = subprocess.run(
                            [java, "-ea", "-cp", str(temp), classes[0]], cwd=temp,
                            stdin=subprocess.DEVNULL, capture_output=True, text=True,
                            timeout=20, check=False,
                        )
                        if result.returncode != 0:
                            add_error(errors, path, f"Java smoke test {classes[0]} failed: "
                                      + (result.stderr or result.stdout).strip())
                        elif path in (A2_REVIEW_PAGE, A2_REVIEW_PAGE_2):
                            paper = "A" if path == A2_REVIEW_PAGE else "B"
                            labels = re.findall(
                                r"^([AB]\d\.\d+) .+ \| expected .+ \| actual .+ \| PASS$",
                                result.stdout, re.M,
                            )
                            expected = [f"{paper}{block_number}.{i}" for i in range(1, 5)]
                            if sorted(labels) != expected:
                                add_error(errors, path, f"{classes[0]} needs four distinct passing test records")
                    elif path in (A2_REVIEW_PAGE, A2_REVIEW_PAGE_2):
                        add_error(errors, path, f"{classes[0]} needs a runnable test program")
                except subprocess.TimeoutExpired:
                    add_error(errors, path, f"Java block {block_number} timed out")

    for course in (ROOT / "as-9618", ROOT / "a2-9618"):
        for path in sorted(course.glob("*.md")):
            text = path.read_text(encoding="utf-8")
            if re.search(r"\bpython\b", text, flags=re.IGNORECASE):
                add_error(errors, path, "AS/A2 student content must use Java, not Python")


def check_python_code_blocks(errors: list[str]) -> None:
    for path in sorted(CONTENT_PAGES):
        for block_number, code in enumerate(code_blocks(path.read_text(encoding="utf-8"), "python"), 1):
            try:
                compile(code, str(path), "exec")
            except SyntaxError as error:
                add_error(errors, path, f"Python block {block_number} syntax error: {error.msg}")
                continue
            # Short fragments are syntax-checked. Complete examples declare a main
            # entry point that runs deterministic checks; interactive mode is opt-in.
            if not re.search(r"^if __name__ == [\"']__main__[\"']:", code, re.MULTILINE):
                continue
            with tempfile.TemporaryDirectory(prefix="cs-check-python-") as temp_name:
                temp = Path(temp_name)
                source = temp / "example.py"
                source.write_text(code, encoding="utf-8")
                try:
                    result = subprocess.run(
                        [sys.executable, "-I", str(source)], cwd=temp,
                        stdin=subprocess.DEVNULL, capture_output=True, text=True,
                        timeout=10, check=False,
                    )
                    if result.returncode != 0:
                        add_error(errors, path, f"Python example {block_number} failed: "
                                  + (result.stderr or result.stdout).strip())
                except subprocess.TimeoutExpired:
                    add_error(errors, path, f"Python example {block_number} timed out")


def without_code(text: str) -> str:
    return re.sub(r"^[ \t]*```[^\n]*\n.*?^[ \t]*```[ \t]*$", "", text,
                  flags=re.MULTILINE | re.DOTALL)


def numbered_parts(text: str) -> list[tuple[int, str]]:
    text = without_code(text)
    matches = list(re.finditer(r"^(\d+)\.(?:[ \t]+|$)", text, flags=re.MULTILINE))
    return [(int(match.group(1)), text[match.end():matches[index + 1].start()
             if index + 1 < len(matches) else len(text)]) for index, match in enumerate(matches)]


def answer_marks(text: str) -> int:
    total = 0
    for line in text.splitlines():
        marks = [int(mark) for mark in BOLD_MARK_RE.findall(line)]
        # A final subtotal repeats the preceding point allocations on that line.
        total += marks[-1] if len(marks) > 1 and sum(marks[:-1]) == marks[-1] else sum(marks)
    return total


def check_assessment_alignment(errors: list[str]) -> None:
    for path in sorted(REVIEW_PAGES):
        text = path.read_text(encoding="utf-8")
        for match in re.finditer(r"^## Question (\d+) [^\n]*\n(.*?)(?=^## |\Z)", text, re.M | re.S):
            number = match.group(1)
            questions = numbered_parts(match.group(2))
            answer = re.search(rf"^### Question {number} Indicative Marking Points[^\n]*\n(.*?)(?=^##[#]? |\Z)",
                               text, re.M | re.S)
            if not answer:
                continue
            answers = numbered_parts(answer.group(1))
            # Whole-response level schemes and bullet rubrics have no numbered
            # parts. Numbered schemes must match both part order and allocation.
            if questions and answers:
                expected = list(range(1, len(questions) + 1))
                if [n for n, _ in questions] != expected or [n for n, _ in answers] != expected:
                    add_error(errors, path, f"Question {number} answer part numbers do not match question parts")
                    continue
                for (part, question), (_, response) in zip(questions, answers):
                    expected_marks = sum(int(mark) for mark in BOLD_MARK_RE.findall(question))
                    actual = answer_marks(response)
                    if actual != expected_marks:
                        add_error(errors, path, f"Question {number}.{part} answer marks total {actual}, expected {expected_marks}")
                    if path == AS_REVIEW_PAGE_2 and number == "2":
                        # Counting internally does not meet the required output.
                        points = response.partition("\n\n")[0]
                        if not re.search(r"\b(?:display|output|report)\s+(?:the\s+)?count\b", points, re.I):
                            add_error(errors, path, f"Question 2.{part} must award credit for reporting the count")

    for path in sorted(EXPECTED_CHAPTERS):
        text = path.read_text(encoding="utf-8")
        for match in re.finditer(r"^#{2,4} ([^\n]*[Dd]rill)\s*$", text, re.MULTILINE):
            remaining = text[match.end():]
            end = re.search(r"^#{2,6} ", remaining, re.MULTILINE)
            questions = remaining[:end.start()] if end else remaining
            total = re.search(r"\*\*Total: (\d+) marks\*\*", questions)
            if total:
                actual = sum(int(mark) for mark in BOLD_MARK_RE.findall(without_code(questions[:total.start()])) )
                if actual != int(total.group(1)):
                    add_error(errors, path, f"{match.group(1)} marks total {actual}, expected {total.group(1)}")


def check_chapter_overviews(errors: list[str]) -> None:
    mindmap_fence = re.compile(
        r"^```mermaid\s*\n\s*mindmap\b",
        flags=re.MULTILINE,
    )
    for path in sorted(EXPECTED_CHAPTERS):
        text = path.read_text(encoding="utf-8")
        if mindmap_fence.search(text):
            add_error(errors, path, "chapter inventory must not use a Mermaid mindmap fence")

    for path, (overview_heading, legacy_anchor, expected_topics) in OVERVIEW_CONTRACTS.items():
        text = path.read_text(encoding="utf-8")
        lines = text.splitlines()

        try:
            heading_index = lines.index(overview_heading)
        except ValueError:
            add_error(errors, path, f"missing overview heading: {overview_heading}")
            continue

        try:
            anchor_index = next(
                index
                for index, line in enumerate(lines)
                if f'id="{legacy_anchor}"' in line and 'class="legacy-anchor"' in line
            )
        except StopIteration:
            add_error(errors, path, f"missing legacy overview anchor: {legacy_anchor}")
        else:
            if anchor_index >= heading_index:
                add_error(errors, path, "legacy overview anchor must appear before the new heading")

        level = len(overview_heading) - len(overview_heading.lstrip("#"))
        end_index = len(lines)
        for index in range(heading_index + 1, len(lines)):
            if lines[index] == "---":
                end_index = index
                break
            match = re.match(r"^(#{1,6})\s+\S", lines[index])
            if match and len(match.group(1)) <= level:
                end_index = index
                break

        overview_lines = lines[heading_index + 1 : end_index]
        topic_prefix = "#" * (level + 1) + " "
        topic_positions = [
            index
            for index, line in enumerate(overview_lines)
            if line.startswith(topic_prefix)
        ]
        actual_topics = [overview_lines[index][len(topic_prefix) :] for index in topic_positions]
        if actual_topics != expected_topics:
            add_error(
                errors,
                path,
                "overview task areas must be exactly: " + "; ".join(expected_topics),
            )
            continue

        intro = "\n".join(overview_lines[: topic_positions[0]]).strip()
        if not intro or re.search(r"[<>]", intro):
            add_error(errors, path, "overview must begin with one plain Markdown instruction sentence")

        information_units = len(actual_topics)
        for topic_index, topic_name in enumerate(actual_topics):
            start = topic_positions[topic_index] + 1
            end = (
                topic_positions[topic_index + 1]
                if topic_index + 1 < len(topic_positions)
                else len(overview_lines)
            )
            topic_text = "\n".join(overview_lines[start:end])
            cn_hints = re.findall(r'<span lang="zh-CN">[^<]+</span>', topic_text)
            statements = re.findall(r"^- \S.+$", topic_text, flags=re.MULTILINE)
            exam_cues = re.findall(r"^\*\*Exam cue:\*\* \S.+$", topic_text, flags=re.MULTILINE)

            if len(cn_hints) != 1:
                add_error(errors, path, f"{topic_name} must contain exactly one Chinese hint")
            if len(statements) != 3:
                add_error(
                    errors,
                    path,
                    f"{topic_name} must contain exactly three core statements, found {len(statements)}",
                )
            if len(exam_cues) != 1:
                add_error(errors, path, f"{topic_name} must contain exactly one Exam cue")

            information_units += len(cn_hints) + len(statements) + len(exam_cues)

        if not 20 <= information_units <= 28:
            add_error(
                errors,
                path,
                f"overview has {information_units} information units; expected 20 to 28",
            )


def check_marked_content(errors: list[str]) -> None:
    check_diagnostic_examples(errors)
    check_editorial_contracts(errors)
    check_syllabus_alignment_contracts(errors)
    check_chapter_overviews(errors)
    check_marked_chapter_contracts(errors, "Phase 2", PHASE2_CHAPTERS)
    check_marked_chapter_contracts(errors, "Phase 3", PHASE3_CHAPTERS)
    check_marked_chapter_contracts(errors, "Phase 4", PHASE4_CHAPTERS)

    check_mixed_review(
        errors,
        IG_PAPER1_REVIEW_PAGE,
        6,
        [
            "Original practice paper",
            "1 hour 45 minutes",
            "0478, examinations 2026–2028, Version 6",
            "Question 6 — Automated and Emerging Technologies [12]",
            "**45** | **15** | **15**",
        ],
    )
    check_mixed_review(
        errors,
        IG_PAPER1_REVIEW_PAGE_2,
        6,
        [
            "Original practice paper",
            "independent second set",
            "1 hour 45 minutes",
            "Question 6 — Automated and Emerging Technologies [12]",
            "**45** | **15** | **15**",
        ],
    )
    check_mixed_review(
        errors,
        IG_REVIEW_PAGE,
        7,
        [
            "Original practice paper",
            "1 hour 45 minutes",
            "Question 7 — Integrated Programming Scenario [15]",
            "Total: **75 marks**",
        ],
    )
    check_mixed_review(
        errors,
        IG_REVIEW_PAGE_2,
        7,
        [
            "Original practice paper",
            "independent second set",
            "1 hour 45 minutes",
            "Question 7 — Integrated Programming Scenario [15]",
            "Total: 75 marks",
        ],
    )
    check_mixed_review(
        errors,
        AS_PAPER1_REVIEW_PAGE,
        8,
        [
            "Original practice paper",
            "1 hour 30 minutes",
            "Question 8 — Databases [10]",
            "**45** | **30**",
        ],
    )
    check_mixed_review(
        errors,
        AS_PAPER1_REVIEW_PAGE_2,
        8,
        [
            "Original practice paper",
            "independent second set",
            "1 hour 30 minutes",
            "Question 8 — Databases [10]",
            "**45** | **30**",
        ],
    )
    check_mixed_review(
        errors,
        AS_REVIEW_PAGE,
        7,
        [
            "Original practice paper",
            "2 hours",
            "Question 7 — Integrated Pseudocode Scenario [15]",
            "Total: **75 marks**",
        ],
    )
    check_mixed_review(
        errors,
        AS_REVIEW_PAGE_2,
        7,
        [
            "Original practice paper",
            "independent second set",
            "2 hours",
            "Question 7 — Integrated Pseudocode Scenario [15]",
            "Total: 75 marks",
        ],
    )
    check_mixed_review(
        errors,
        A2_PAPER3_REVIEW_PAGE,
        8,
        [
            "Original practice paper",
            "Review — Set A",
            "1 hour 30 minutes",
            "Sections 13–20",
            "Question 8 — Further Programming [9]",
            "Total: 75 marks",
        ],
    )
    check_mixed_review(
        errors,
        A2_PAPER3_REVIEW_PAGE_2,
        8,
        [
            "Original practice paper",
            "independent second set",
            "1 hour 30 minutes",
            "Question 8 — Program Design [9]",
            "**45** | **30**",
        ],
    )
    check_mixed_review(
        errors,
        A2_REVIEW_PAGE,
        3,
        [
            "Original practice paper",
            "2 hours 30 minutes",
            "Java console mode",
            "complete program code and evidence of testing",
            "Question 3 — Clinic Queue and Direct Lookup [24]",
            "75 marks",
        ],
    )
    check_mixed_review(
        errors,
        A2_REVIEW_PAGE_2,
        3,
        [
            "Original practice paper",
            "independent second practical set",
            "2 hours 30 minutes",
            "Java console mode",
            "Question 3 — Search Tree Catalogue [24]",
            "75 marks",
        ],
    )
    check_review_independence(errors, IG_REVIEW_PAGE, IG_REVIEW_PAGE_2)
    check_review_independence(errors, IG_PAPER1_REVIEW_PAGE, IG_PAPER1_REVIEW_PAGE_2)
    check_review_independence(errors, AS_REVIEW_PAGE, AS_REVIEW_PAGE_2)
    check_review_independence(errors, AS_PAPER1_REVIEW_PAGE, AS_PAPER1_REVIEW_PAGE_2)
    check_review_independence(errors, A2_PAPER3_REVIEW_PAGE, A2_PAPER3_REVIEW_PAGE_2)
    check_review_independence(errors, A2_REVIEW_PAGE, A2_REVIEW_PAGE_2)
    check_ao_totals(errors, IG_PAPER1_REVIEW_PAGE, 45, 15, 15)
    check_ao_totals(errors, IG_PAPER1_REVIEW_PAGE_2, 45, 15, 15)
    check_ao_totals(errors, AS_PAPER1_REVIEW_PAGE, 45, 30)
    check_ao_totals(errors, AS_PAPER1_REVIEW_PAGE_2, 45, 30)
    check_ao_totals(errors, A2_PAPER3_REVIEW_PAGE, 45, 30)
    check_ao_totals(errors, A2_PAPER3_REVIEW_PAGE_2, 45, 30)
    check_assessment_alignment(errors)


def check_cdn_versions(errors: list[str]) -> None:
    index = ROOT / "index.html"
    text = index.read_text(encoding="utf-8")
    packages = CDN_RE.findall(text)
    if not packages:
        add_error(errors, index, "no jsDelivr npm dependencies found")
        return

    for package in packages:
        if not EXACT_VERSION_RE.match(package):
            add_error(errors, index, f"CDN dependency is not pinned to an exact version: {package}")


def check_syllabus_conventions(errors: list[str]) -> None:
    ig_pages = sorted((ROOT / "ig-0478").glob("*.md"))
    for path in ig_pages:
        text = path.read_text(encoding="utf-8")
        if re.search(r"^\s*IF\b.*\bTHEN\s*$", text, re.MULTILINE):
            add_error(errors, path, "uses same-line IF ... THEN instead of the 0478 pseudocode format")
        if re.search(r"ORDER BY[^;\n]*\b(?:ASC|DESC)\s*;", text, re.IGNORECASE):
            add_error(errors, path, "uses ASC/DESC instead of the active 0478 ASCENDING/DESCENDING notation")
        for call in re.finditer(r"\bROUND\s*\((?=([^\n]*))", text, re.IGNORECASE):
            # Only count separators in ROUND itself, e.g. ROUND(Area(W, H), 2).
            depth = 0
            start = 0
            arguments = []
            for index, char in enumerate(call[1]):
                if not depth and char in ",)":
                    arguments.append(call[1][start:index].strip())
                    if char == ")":
                        break
                    start = index + 1
                elif char == "(":
                    depth += 1
                elif char == ")":
                    depth -= 1
            else:
                arguments = []
            if len(arguments) != 2 or not all(arguments):
                add_error(errors, path, "0478 ROUND must use ROUND(value, places)")
        for block in re.findall(r"```(?:text|pseudocode)\s*\n(.*?)```", text, re.DOTALL | re.IGNORECASE):
            if re.search(r"\bRAND\s*\(", block, re.IGNORECASE):
                add_error(errors, path, "0478 pseudocode must use RANDOM(), not 9618 RAND(x)")

    for course in ("as-9618", "a2-9618"):
        for path in sorted((ROOT / course).glob("*.md")):
            text = path.read_text(encoding="utf-8")
            if re.search(r"\bRANDOM\s*\(\s*\)", text, re.IGNORECASE):
                add_error(errors, path, "9618 content must use RAND(x), not 0478 RANDOM()")
            for block in code_blocks(text, "text") + code_blocks(text, "pseudocode"):
                # Check explicit scalar declarations only. Many examples are fragments.
                types = {}
                for names, kind in re.findall(r"^\s*DECLARE\s+([\w, ]+)\s*:\s*(\w+)\s*$", block, re.M | re.I):
                    for name in names.split(","):
                        types[name.strip().upper()] = kind.upper()
                for target in re.findall(r"^\s*READFILE\s+[^,\n]+,\s*(\w+)\s*$", block, re.M | re.I):
                    if types.get(target.upper(), "STRING") != "STRING":
                        add_error(errors, path, f"READFILE must read text into a STRING, found {target}")

    forbidden_regressions = {
        AS_PAPER1_REVIEW_PAGE_2: [
            "Add hexadecimal `9A` and `37`",
            "Compare POP3 and IMAP",
            "virtual memory allows a program",
        ],
        IG_PAPER1_REVIEW_PAGE_2: ["artificial neural network may learn"],
        ROOT / "ig-0478" / "chapter-2.md": ["| Final byte |"],
        ROOT / "as-9618" / "chapter-2.md": [
            "can only be accessed by devices in the same LAN",
            "only accessible within LAN; assigned by router",
        ],
        ROOT / "ig-0478" / "chapter-4.md": ["State what is meant by a buffer"],
        ROOT / "ig-0478" / "chapter-5.md": [
            "browser can use the server’s public key to encrypt data",
            "server uses its private key to decrypt",
        ],
        ROOT / "a2-9618" / "chapter-19.md": [
            "THEN RETURN",
            "THEN Node <-",
            "ELSE Node <-",
        ],
    }
    for path, phrases in forbidden_regressions.items():
        text = path.read_text(encoding="utf-8")
        for phrase in phrases:
            if phrase.casefold() in text.casefold():
                add_error(errors, path, f"contains a known syllabus/content regression: {phrase}")


def check_svg_xml(errors: list[str]) -> None:
    for path in sorted((ROOT / "assets").glob("*.svg")):
        try:
            ET.parse(path)
        except ET.ParseError as error:
            add_error(errors, path, f"invalid SVG XML: {error}")


def relative_luminance(colour: str) -> float:
    """WCAG sRGB luminance for a six-digit colour token."""
    channels = [value / 255 for value in bytes.fromhex(colour)]
    linear = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in channels]
    return sum(v * weight for v, weight in zip(linear, (0.2126, 0.7152, 0.0722)))


def check_accessibility_baseline(errors: list[str]) -> None:
    index = ROOT / "index.html"
    index_text = index.read_text(encoding="utf-8")
    site_script = ROOT / "assets" / "site.js"
    script_text = site_script.read_text(encoding="utf-8")
    style = ROOT / "assets" / "style.css"
    style_text = style.read_text(encoding="utf-8")
    active_js = re.sub(r"/\*.*?\*/|//[^\n]*", "", script_text, flags=re.S)
    transform = active_js.partition("hook.afterEach(")[2].partition("hook.doneEach(")[0]
    if not re.search(r"template\.innerHTML\s*=\s*html;\s*foldAnswers\(template\.content\);"
                     r"\s*return template\.innerHTML;", transform):
        add_error(errors, site_script, "missing foldAnswers call before Docsify inserts HTML")
    if 'role="alert"' not in transform or re.search(r"\breturn\s+html\b", transform):
        add_error(errors, site_script, "unsafe fallback for unfurled answers")
    if not re.search(r"if \(!isAnswerHeading\(heading\) \|\| heading\.closest\('details'\)\) return;", active_js):
        add_error(errors, site_script, "incorrect disclosure guard")
    if ("var level = drill ? 2 : headingLevel(heading);" not in active_js
            or "drill ? endsDrill(heading, node) : endsAnswer(heading, node)" not in active_js):
        add_error(errors, site_script, "missing drill boundary protection")
    if not re.search(r"student\.addEventListener\('click',\s*(?:function\s*\(\)|\(\)\s*=>)\s*"
                     r"(?:\{\s*window\.print\(\);?\s*\}|window\.print\(\))\s*\);", active_js):
        add_error(errors, site_script, "student button must use ordinary printing")
    if not re.search(r"'afterprint',\s*(?:function\s*\(\)|\(\)\s*=>)\s*\{\s*"
                     r"section\.classList\.remove\('print-with-answers'\)", active_js):
        add_error(errors, site_script, "missing print mode reset after printing or cancelling")
    if "summary.textContent = answerCaption(heading)" not in active_js or "title.textContent = answerCaption(title)" not in active_js:
        add_error(errors, site_script, "missing answer caption protection")
    if not re.search(r"target\s*\?\s*target\.closest\('\.answer-disclosure'\)\s*:\s*inIndexedAnswer\(href\)", active_js):
        add_error(errors, site_script, "missing cross-page answer classification")
    select = active_js.partition("function selectSearchResult(event)")[2].partition("pendingSearch = link.hash")[0]
    if not select or re.search(r"if\s*\([^;]*narrowScreen[^;]*\)\s*return", select):
        add_error(errors, site_script, "search selection must work on both layouts")
    if not re.search(r"'focusin'[^}]*\.markdown-section[^}]*classList\.remove\('close'\)", active_js):
        add_error(errors, site_script, "mobile drawer must close when focus enters content")
    if not re.search(r"if \(title && subpart && !answer\) \{[^{}]*title\.textContent\s*=[^{}]*part\[0\]", active_js):
        add_error(errors, site_script, "missing search answer title protection")
    if not re.search(r"if \(answer \|\| subpart\)\s*\{\s*excerpt\.textContent = answer \? "
                     r"'Open to view answers' : 'Open to view this part';\s*return;", active_js):
        add_error(errors, site_script, "missing search answer redaction")
    if "href.split('?')[0] === '#/'" not in active_js or "result.remove()" not in active_js:
        add_error(errors, site_script, "missing search filter for Docsify's automatic cover entry")
    if not re.search(r"if \(prompt\)\s*\{\s*title\.textContent = 'Exam practice ' \+ prompt\[1\];"
                     r"\s*rawText = prompt\[2\];", active_js):
        add_error(errors, site_script, "missing search prompt for heading-only questions")
    active_css = re.sub(r"/\*.*?\*/", "", style_text, flags=re.S)
    print_css = active_css.partition("@media print")[2]
    if not re.search(r"\.markdown-section:not\(\.print-with-answers\) \.answer-disclosure,\s*"
                     r"\.answer-disclosure > summary\s*\{\s*display:\s*none\s*!important;\s*\}", print_css):
        add_error(errors, style, "missing student print answer exclusion rule")
    for selectors, declarations in re.findall(r"([^{}]+)\{([^{}]*)\}", print_css):
        if not re.search(r"\bdisplay\s*:\s*(?!\s*none\b)\S", declarations, re.I):
            continue
        for selector in selectors.split(","):
            # Include qualified variants such as details.answer-disclosure[open].
            selector = selector.replace(":not(.print-with-answers)", "").strip()
            if (".print-with-answers" not in selector
                    and re.search(r"(?:\.answer-disclosure\b|\bdetails\b|\[open\])[^\s>+~]*$", selector)):
                add_error(errors, style, "conflicting student print display override")
                break
    if not re.search(r"@media screen and \(min-width: 769px\)\s*\{\s*body\.close \.sidebar\s*\{\s*visibility:\s*hidden;", active_css):
        add_error(errors, style, "closed desktop sidebar remains in tab order")

    # The standalone print rules must work even when the stylesheet is unavailable.
    fallback = re.sub(r"/\*.*?\*/", "", index_text.partition('<style media="print">')[2].partition('</style>')[0],
                      flags=re.S)
    if not re.search(r"article#main:not\(\.print-with-answers\) \.answer-disclosure[^{}]*"
                     r"\{[^{}]*display:\s*none\s*!important", fallback):
        add_error(errors, index, "missing independent student print protection")
    if not re.search(r"\.markdown-section pre code\s*\{[^{}]*white-space:\s*pre-wrap\b", fallback):
        add_error(errors, index, "missing independent print wrapping for code")

    index_contracts = [
        ('relativePath: true', "relative Markdown link resolution"),
        ('class="skip-link"', "a keyboard skip link"),
        ('href="#main-content"', "a skip-link target"),
    ]
    for needle, description in index_contracts:
        if needle not in index_text:
            add_error(errors, index, f"missing {description}")

    script_contracts = [
        ("main.id = 'main-content'", "a persistent main content target"),
        ("main.tabIndex = -1", "a programmatically focusable main target"),
        ("prepareSkipLink", "route-safe skip-link processing"),
        ("querySelector('.cover.show .cover-course-action')", "cover skip destination"),
        ("querySelector('article.markdown-section')", "article skip destination"),
        ("event.preventDefault()", "skip-link hash-router protection"),
        ("event.stopImmediatePropagation()", "skip-link router-event isolation"),
        ("main.focus()", "skip-link focus transfer"),
        ("event.key === 'Enter'", "skip-link keyboard activation"),
        ("answer-disclosure", "native answer disclosure processing"),
        ("text.indexOf('indicative marking points')", "indicative marking point disclosure"),
        ("'beforeprint'", "explicit answer printing"),
        ("'afterprint'", "restoring folded answers after printing"),
        ("preparePageContents", "chapter and paper contents navigation"),
        ("revealContentAnchor", "answer-aware anchor navigation"),
        ("panel.addEventListener('click', selectSearchResult", "mobile search result selection"),
        ("focusSearchResult();", "search focus after route changes"),
        ("text.endsWith(' drill answers')", "targeted-drill answer disclosure processing"),
        ("text === 'file-operation check answers'", "file-operation answer disclosure processing"),
        ("details.appendChild(summary)", "native keyboard-operable answer summary"),
        ("table-scroll", "focusable horizontal table processing"),
        ("course-hub-return", "course-bounded pagination return"),
        ("prepareChapterOverviews", "chapter overview preparation"),
        ("chapter-overview", "stable chapter overview wrapper"),
        ("overview-topic", "stable overview task-area wrapper"),
    ]
    for needle, description in script_contracts:
        if needle not in script_text:
            add_error(errors, site_script, f"missing {description}")

    style_contracts = [
        (":focus-visible", "visible keyboard focus styling"),
        ("outline: 3px solid var(--focus)", "keyboard focus outline"),
        ("prefers-reduced-motion: reduce", "reduced-motion support"),
        ("@media print", "A4 print styling"),
        ("--muted: #59697d", "contrast-safe muted text"),
        ("--code-bg: #111c2e", "stable code-block background"),
        ("--code-text: #e5edf7", "contrast-safe code-block text"),
        ("--code-punctuation: #cbd5e1", "contrast-safe code punctuation"),
        ("--code-tag: #7dd3fc", "contrast-safe code tags"),
        ("background: var(--code-bg); color: var(--code-text)", "code-block foreground/background pairing"),
        (".markdown-section pre .token.punctuation", "code punctuation override"),
        (".markdown-section pre .token.tag", "code tag override"),
        (".chapter-overview", "chapter overview layout styling"),
        (".overview-topic", "overview task-area styling"),
        (".overview-route", "responsive semantic route styling"),
        ("break-inside: avoid", "print-safe overview task areas"),
    ]
    for needle, description in style_contracts:
        if needle not in style_text:
            add_error(errors, style, f"missing {description}")

    colours = dict(re.findall(r"--([\w-]+):\s*#([0-9a-fA-F]{6})\s*;", style_text))
    if not {"focus", "soft", "code-bg"} <= colours.keys():
        add_error(errors, style, "missing focus or background colour token")
    else:
        focus = relative_luminance(colours["focus"])
        for background in ("ffffff", colours["soft"], colours["code-bg"]):
            low, high = sorted((focus, relative_luminance(background)))
            if (high + 0.05) / (low + 0.05) < 3:
                add_error(errors, style, f"focus contrast below 3:1 on #{background}")


def check_mermaid_runtime(errors: list[str]) -> None:
    index = ROOT / "index.html"
    index_text = index.read_text(encoding="utf-8")
    site_script = ROOT / "assets" / "site.js"
    script_text = site_script.read_text(encoding="utf-8")
    style = ROOT / "assets" / "style.css"
    style_text = style.read_text(encoding="utf-8")

    index_contracts = [
        ("startOnLoad: false", "Docsify-owned Mermaid rendering"),
        ("flowchart: { useMaxWidth: false }", "natural-width flowcharts"),
        ("sequence: { useMaxWidth: false }", "natural-width sequence diagrams"),
        ("state: { useMaxWidth: false }", "natural-width state diagrams"),
        ("er: { useMaxWidth: false }", "natural-width ER diagrams"),
    ]
    for needle, description in index_contracts:
        if needle not in index_text:
            add_error(errors, index, f"missing {description}")

    script_contracts = [
        ("tightenMermaidSvg", "defensive Mermaid viewBox tightening"),
        ("contentRatio >= 0.3", "Mermaid empty-canvas threshold"),
        ("excessWidth <= 64 && excessHeight <= 64", "Mermaid excess-space threshold"),
        ("Scrollable diagram:", "accessible overflowing diagram labels"),
        ("prepareMermaidDiagrams", "post-render Mermaid preparation"),
    ]
    for needle, description in script_contracts:
        if needle not in script_text:
            add_error(errors, site_script, f"missing {description}")

    style_contracts = [
        (".mermaid svg", "Mermaid SVG sizing rules"),
        ("overflow-x: auto", "local horizontal diagram scrolling"),
        ("max-width: none", "natural-width Mermaid SVGs"),
        ("margin-inline: auto", "centred compact Mermaid SVGs"),
    ]
    for needle, description in style_contracts:
        if needle not in style_text:
            add_error(errors, style, f"missing {description}")


def check_runtime(errors: list[str]) -> None:
    """Exercise the site callbacks with Node's built-ins, without a browser install."""
    node = shutil.which("node")
    if not node:
        errors.append("Site runtime checks require node on PATH")
        return
    try:
        result = subprocess.run([node, "scripts/test_site_runtime.js"], cwd=ROOT, timeout=10,
                                capture_output=True, text=True, check=False)
    except subprocess.TimeoutExpired:
        errors.append("Site runtime checks timed out")
        return
    if result.returncode:
        errors.append("Site runtime: " + (result.stderr or result.stdout).strip())


def check_pages_artifact(errors: list[str]) -> None:
    workflow = ROOT / ".github" / "workflows" / "check-site.yml"
    if not workflow.is_file():
        add_error(errors, workflow, "missing site check and deployment workflow")
        return
    text = workflow.read_text(encoding="utf-8")
    steps = re.split(r"^      - ", text, flags=re.M)
    upload = next((step for step in steps if "uses: actions/upload-pages-artifact@" in step), "")
    step_id = re.search(r"^\s*id:\s*([\w-]+)\s*$", upload, re.M)
    if (not step_id or f"steps.{step_id[1]}.outputs.artifact_id" not in text
            or "needs.site-check.outputs.artifact_id" not in text):
        add_error(errors, workflow, "Pages artifact ID must come from the upload step")


def main() -> int:
    errors: list[str] = []
    source_ids = check_source_manifest(errors)
    check_semantic_audit_registers(errors, source_ids)
    check_mark_scheme_links(errors)
    check_chapter_inventory(errors)
    check_headings_and_fences(errors)
    check_chapter_heading_numbering(errors)
    check_references(errors)
    check_navigation(errors)
    check_marked_content(errors)
    check_source_label_contracts(errors)
    check_cdn_versions(errors)
    check_syllabus_conventions(errors)
    check_svg_xml(errors)
    check_accessibility_baseline(errors)
    check_mermaid_runtime(errors)
    check_pages_artifact(errors)
    for message in check_answer_reuse():
        print(f"Manual review: {message}")

    if not errors:
        check_runtime(errors)
    if not errors:
        # Only run executable examples after the static checks have passed.
        check_java_code_blocks(errors)
        check_python_code_blocks(errors)

    if errors:
        print(f"Site checks failed with {len(errors)} error(s):")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Site checks passed:")
    print("- site runtime callbacks, fallback routing and Pages artifact references pass")
    print("- 30 expected chapter files are present")
    print("- every student content page has one H1 and consistent heading levels")
    print("- chapter headings contain no page-order numbers, duplicate H2s or bare map references")
    print("- local Markdown/HTML references resolve")
    print("- root navigation is hub-only and course sidebars stay course-only and complete")
    print("- explicit search paths include all student content and exclude coverage.md")
    print("- all 30 chapters satisfy the editorial, identity and 10/20-mark contracts")
    print("- all 21 registered chapter overviews satisfy the title, anchor, four-area and 20-28-unit contracts")
    print("- student pages contain no maintainer headings, raw font tags or legacy keyword labels")
    print("- source labels distinguish official evidence from original exam-style guidance")
    print(
        f"- all {len(source_ids)} registered official sources have Cambridge URLs, "
        "SHA-256 values and authority metadata; no PDFs are stored in the repository"
    )
    print("- MS and linked QP subquestions match registered topics, documents and pages")
    print("- exam and drill answers have foldable headings and non-empty sections")
    print("- all three semantic audit registers match coverage.md and finish with verified status")
    print("- both IGCSE Paper 1 sets have 6 questions, 75 marks and AO1/AO2/AO3 45/15/15")
    print("- IGCSE Paper 2 chapters satisfy worked-example and exact 10/20-mark contracts")
    print("- both IGCSE Paper 2 reviews have 7 questions, 75 marks and 7 indicative answer sets")
    print("- both AS Paper 1 sets have 8 questions, 75 marks and AO1/AO2 45/30")
    print("- AS Paper 2 chapters satisfy worked-example and exact 10/20-mark contracts")
    print("- both AS Paper 2 reviews have 7 questions, 75 marks and 7 indicative answer sets")
    print("- both A2 Paper 3 reviews have 8 questions, 75 marks and AO1/AO2 45/30")
    print("- A2 Paper 4 chapters satisfy worked-example and exact 10/20-mark contracts")
    print("- both A2 Paper 4 reviews have 3 questions, 75 marks and 3 indicative answer sets")
    print("- every A/B review pair remains below the 65% near-duplicate threshold")
    print(
        f"- all {len(EXPECTED_SYLLABUS_OBJECTIVE_IDS)} objective/atomic-child rows "
        "have structurally valid teaching, question and answer links"
    )
    print("- known 0478 pseudocode/SQL and syllabus-scope regressions are rejected")
    print("- 0478 ROUND/RANDOM and 9618 RAND conventions remain distinct")
    print("- all AS/A2 Java examples compile for Java 17 and every main runs; Python blocks compile and complete examples run")
    print("- numbered review answers match their questions and allocations; declared drill totals agree")
    print("- jsDelivr npm dependencies use exact versions")
    print("- all SVG assets contain well-formed XML")
    print("- skip link, keyboard focus, contrast-safe code styling, answer/table/pagination scripting, print and reduced-motion checks pass")
    print("- Mermaid uses one render path, natural SVG sizes and guarded local overflow")
    return 0


if __name__ == "__main__":
    sys.exit(main())
