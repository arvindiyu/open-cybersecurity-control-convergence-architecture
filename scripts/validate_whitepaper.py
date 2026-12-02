#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Arvind Janardhanan
"""Consistency, completeness, and neutrality checks for the control-map whitepaper.

Usage: python3 scripts/validate_whitepaper.py
Exit code 0 when no errors are found; warnings do not fail the run.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

FUNCTIONS = {"Preventive", "Detective", "Responsive"}
TIERS = {"Required", "Emerging", "Experimental"}
CLAIM_TYPES = {
    "Source Fact",
    "Normative Control",
    "Design Recommendation",
    "Example",
    "Open Decision",
    "Unverified",
}
WORKFLOW_HEADINGS = [
    "Control objective",
    "Applied location",
    "Trigger",
    "Inputs",
    "Authority decision",
    "Contributors",
    "Outputs",
    "Evidence",
    "Owner action",
    "Exception and failure path",
    "Alternative implementation",
    "Validation",
]

# Organization and product names that must never appear anywhere.
BANNED_EVERYWHERE = [
    r"nike", r"wiz", r"wizos", r"crowdstrike", r"falcon", r"akamai", r"palo\s*alto",
    r"paloalto", r"prisma", r"cortex", r"xsiam", r"xsoar", r"securecode", r"s@s",
    r"maestro", r"splunk", r"zscaler", r"netskope", r"okta", r"sentinelone", r"snyk",
    r"checkmarx", r"veracode", r"ghec", r"terraform", r"cloudtrail", r"defend",
    r"github\s+app", r"codeowners", r"cosign", r"jira",
]
# Cloud provider names: allowed only in docs/references.md.
BANNED_OUTSIDE_REFERENCES = [
    r"aws", r"amazon", r"azure", r"microsoft", r"google", r"gcp", r"gke", r"aks",
    r"eks", r"irsa", r"ibm",
]

ACRONYM_ALLOW = {
    "L0", "L1", "L2", "L3", "ID", "IDS", "WF", "OR", "AND", "TLDR",
    "JSON", "XML", "PDF", "URL", "ISO", "IEC", "ECMA", "DOI", "ACM",
    "SP", "CSWP", "NIST", "TC54", "LF", "UTC", "README", "WHITEPAPER", "LICENSE", "LICENSE-CODE",
}

FENCE_RE = re.compile(r"```.*?```", re.S)
INLINE_CODE_RE = re.compile(r"`[^`]*`")
URL_RE = re.compile(r"https?://\S+|<https?://[^>]+>")
INLINE_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
REF_DEF_RE = re.compile(r"^\[([^\]]+)\]:\s*(\S+)\s*$", re.M)
REF_USE_RE = re.compile(r"\[([A-Z]{2,5}-\d{2,3})\](?![\(:])")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$", re.M)

errors: list[str] = []
warnings: list[str] = []


def rel(p: Path) -> str:
    return str(p.relative_to(ROOT))


def strip_code(text: str) -> str:
    return INLINE_CODE_RE.sub("", FENCE_RE.sub("", text))


def slugify(heading: str) -> str:
    s = heading.strip().lower()
    s = re.sub(r"[*_`~]", "", s)
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


def anchors(path: Path, cache: dict[Path, set[str]] = {}) -> set[str]:
    if path not in cache:
        text = FENCE_RE.sub("", path.read_text())
        seen: dict[str, int] = {}
        result: set[str] = set()
        for _, title in HEADING_RE.findall(text):
            slug = slugify(title)
            n = seen.get(slug, 0)
            result.add(slug if n == 0 else f"{slug}-{n}")
            seen[slug] = n + 1
        cache[path] = result
    return cache[path]


def markdown_files() -> list[Path]:
    return sorted(p for p in ROOT.rglob("*.md") if ".git" not in p.parts)


def check_links(files: list[Path]) -> None:
    for f in files:
        raw = f.read_text()
        text = FENCE_RE.sub("", raw)
        defs = dict(REF_DEF_RE.findall(text))
        targets = [t for _, t in INLINE_LINK_RE.findall(text)] + list(defs.values())
        for label in REF_USE_RE.findall(text):
            if label not in defs:
                errors.append(f"{rel(f)}: reference link [{label}] has no definition")
        for target in targets:
            target = target.strip("<>")
            if re.match(r"^(https?|mailto):", target):
                continue
            path_part, _, anchor = target.partition("#")
            dest = f if not path_part else (f.parent / path_part).resolve()
            if not dest.exists():
                errors.append(f"{rel(f)}: broken link -> {target}")
                continue
            if anchor and dest.is_file() and dest.suffix == ".md":
                if anchor not in anchors(dest):
                    errors.append(f"{rel(f)}: missing anchor -> {target}")


def table_rows(text: str) -> list[list[str]]:
    rows = []
    for line in text.splitlines():
        if line.startswith("|") and not re.match(r"^\|[\s\-:|]+\|$", line):
            rows.append([c.strip() for c in line.strip().strip("|").split("|")])
    return rows


def load_roles() -> tuple[set[str], set[str]]:
    text = (ROOT / "model/roles.md").read_text()
    teams_section = text.split("## Functional teams", 1)[1].split("## Role catalog", 1)[0]
    teams = {r[0] for r in table_rows(teams_section)[1:]}
    catalog = text.split("## Role catalog", 1)[1].split("## Composite", 1)[0]
    roles: set[str] = set()
    for row in table_rows(catalog)[1:]:
        rid = row[0]
        if not re.fullmatch(r"[A-Z]{2,5}", rid):
            continue
        if rid in roles:
            errors.append(f"model/roles.md: duplicate role {rid}")
        roles.add(rid)
        if len(row) != 8:
            errors.append(f"model/roles.md: role {rid} has {len(row)} columns, expected 8")
            continue
        owner = row[6]
        if not owner:
            errors.append(f"model/roles.md: role {rid} has no operating owner")
        elif owner not in teams:
            errors.append(f"model/roles.md: role {rid} owner '{owner}' is not a defined functional team")
        for col, name in ((3, "what it does"), (4, "consumes"), (5, "produces"), (2, "lifecycle stage")):
            if not row[col]:
                errors.append(f"model/roles.md: role {rid} missing {name}")
    return roles, teams


def load_controls(roles: set[str]) -> dict[str, dict]:
    path = ROOT / "model/controls.md"
    text = path.read_text()
    controls: dict[str, dict] = {}
    sections = re.split(r"^## ", text, flags=re.M)[1:]
    for sec in sections:
        title = sec.splitlines()[0]
        rows = [r for r in table_rows(sec) if re.fullmatch(r"[A-Z]+-\d{2}", r[0])]
        if not rows:
            continue
        for label in ("**Assumptions:**", "**Alternatives:**", "**Claims:**"):
            if label not in sec:
                errors.append(f"model/controls.md: section '{title}' missing {label}")
        for r in rows:
            cid = r[0]
            if len(r) != 9:
                errors.append(f"model/controls.md: {cid} has {len(r)} columns, expected 9")
                continue
            if cid in controls:
                errors.append(f"model/controls.md: duplicate control ID {cid}")
            fn, authority, tier, wf = r[2], r[6], r[7], r[8]
            if fn not in FUNCTIONS:
                errors.append(f"model/controls.md: {cid} invalid function '{fn}'")
            if tier not in TIERS:
                errors.append(f"model/controls.md: {cid} invalid tier '{tier}'")
            if authority not in roles:
                errors.append(f"model/controls.md: {cid} authority '{authority}' is not a defined role")
            m = re.search(r"\[(WF-\d{2})\]", wf)
            if not m:
                errors.append(f"model/controls.md: {cid} has no workflow reference")
            for col, name in ((3, "trigger"), (4, "consumes"), (5, "produces")):
                if not r[col]:
                    errors.append(f"model/controls.md: {cid} missing {name}")
            controls[cid] = {"workflow": m.group(1) if m else None, "added": "(added" in r[1]}
    return controls


def expand_ids(spec: str) -> list[str]:
    ids: list[str] = []
    for token in re.findall(r"[A-Z]+-\d{2}(?:\.\.\d{2})?", spec):
        if ".." in token:
            prefix, rng = token.rsplit("-", 1)
            start, end = rng.split("..")
            ids += [f"{prefix}-{i:02d}" for i in range(int(start), int(end) + 1)]
        else:
            ids.append(token)
    return ids


def check_examples(controls: dict[str, dict]) -> None:
    exercised: dict[str, set[str]] = {}
    for f in sorted((ROOT / "examples").glob("WF-*.md")):
        wid = f.name[:5]
        text = f.read_text()
        heads = {h for _, h in HEADING_RE.findall(FENCE_RE.sub("", text))}
        for h in WORKFLOW_HEADINGS:
            if h not in heads:
                errors.append(f"{rel(f)}: missing template section '{h}'")
        if "```mermaid" not in text:
            errors.append(f"{rel(f)}: missing diagram")
        m = re.search(r"\*\*Controls exercised:\*\*(.*)", text)
        if not m:
            errors.append(f"{rel(f)}: missing 'Controls exercised'")
            continue
        ids = set(expand_ids(m.group(1)))
        exercised[wid] = ids
        for cid in ids:
            if cid not in controls:
                errors.append(f"{rel(f)}: exercises unknown control {cid}")
        if "**Claims illustrated:**" not in text:
            errors.append(f"{rel(f)}: missing 'Claims illustrated'")
    for cid, c in controls.items():
        wf = c["workflow"]
        if wf and wf not in exercised:
            errors.append(f"model/controls.md: {cid} links missing workflow {wf}")
        elif wf and cid not in exercised[wf]:
            errors.append(f"model/controls.md: {cid} links {wf}, but {wf} does not list it under 'Controls exercised'")
    readme = (ROOT / "examples/README.md").read_text()
    for wid in exercised:
        if f"[{wid}]" not in readme:
            errors.append(f"examples/README.md: {wid} not indexed")


def check_registers(files: list[Path]) -> None:
    registers = {
        "C": (ROOT / "docs/claim-register.md", r"C-\d{3}"),
        "A": (ROOT / "docs/assumptions.md", r"A-\d{2}"),
        "D": (ROOT / "docs/alternative-implementations.md", r"D-\d{2}"),
        "R": (ROOT / "docs/references.md", r"R-\d{2}"),
    }
    defined: dict[str, set[str]] = {}
    for key, (path, pat) in registers.items():
        heads = re.findall(rf"^#{{2,3}} ({pat})\b", path.read_text(), re.M)
        if len(heads) != len(set(heads)):
            errors.append(f"{rel(path)}: duplicate IDs")
        defined[key] = set(heads)
    claim_text = registers["C"][0].read_text()
    for block in re.split(r"^## ", claim_text, flags=re.M)[1:]:
        cid = block.split()[0]
        t = re.search(r"\*\*Type:\*\*\s*(.+)", block)
        if not t or t.group(1).strip() not in CLAIM_TYPES:
            errors.append(f"docs/claim-register.md: {cid} invalid or missing type")
        for field in ("**Claim:**", "**Provenance:**", "**Confidence:**", "**Limit:**", "**Example:**", "**Treatment:**"):
            if field not in block:
                errors.append(f"docs/claim-register.md: {cid} missing {field}")
        if not re.search(r"\*\*Example:\*\*\s*\[WF-\d{2}\]", block):
            errors.append(f"docs/claim-register.md: {cid} has no worked example")
    used: dict[str, set[str]] = {k: set() for k in registers}
    for f in files:
        text = f.read_text()
        for key, (path, pat) in registers.items():
            for ref in re.findall(rf"\b({pat})\b", text):
                used[key].add(ref)
                if ref not in defined[key]:
                    errors.append(f"{rel(f)}: undefined reference {ref}")
    for key, (path, pat) in registers.items():
        body_refs: set[str] = set()
        for f in files:
            if f != path:
                body_refs |= set(re.findall(rf"\b({pat})\b", f.read_text()))
        for d in sorted(defined[key] - body_refs):
            warnings.append(f"{rel(path)}: {d} is never referenced outside its register")


def check_diagrams() -> None:
    paper = (ROOT / "WHITEPAPER.md").read_text()
    blocks = [b.strip() for b in re.findall(r"```mermaid\n(.*?)```", paper, re.S)]
    files = sorted((ROOT / "diagrams").glob("*.mmd"))
    if not files:
        errors.append("diagrams/: no diagram sources")
    for f in files:
        if f.read_text().strip() not in blocks:
            errors.append(f"{rel(f)}: not embedded verbatim in WHITEPAPER.md (out of sync)")
        if f.name not in paper:
            errors.append(f"WHITEPAPER.md: no source link to {rel(f)}")


def check_neutrality(files: list[Path]) -> None:
    targets = files + sorted((ROOT / "diagrams").glob("*.mmd")) + [Path(__file__)]
    for f in targets:
        if f == Path(__file__):
            continue
        text = URL_RE.sub("", f.read_text())
        lines = text.splitlines()
        patterns = list(BANNED_EVERYWHERE)
        if f != ROOT / "docs/references.md":
            patterns += BANNED_OUTSIDE_REFERENCES
        for i, line in enumerate(lines, 1):
            for pat in patterns:
                if re.search(rf"(?<![\w-]){pat}(?![\w-])", line, re.I):
                    errors.append(f"{rel(f)}:{i}: vendor or organization term /{pat}/")
            if re.search(r"\bACP\b", line) and not re.search(
                r"Agent Communication Protocol|[Aa]mbiguous|bare|Joins Forces", line
            ):
                errors.append(f"{rel(f)}:{i}: bare 'ACP' without disambiguation")


def check_acronyms(files: list[Path], roles: set[str], controls: dict[str, dict]) -> None:
    glossary = (ROOT / "docs/glossary.md").read_text()
    terms: set[str] = set()
    for row in table_rows(glossary)[1:]:
        for t in re.split(r",\s*|/|\s+", row[0]):
            terms.add(t.strip())
    known = terms | roles | ACRONYM_ALLOW
    prefixes = {cid.split("-")[0] for cid in controls}
    undefined: dict[str, set[str]] = {}
    for f in files:
        if f == ROOT / "docs/references.md":
            continue
        text = URL_RE.sub("", strip_code(f.read_text()))
        text = re.sub(r"\[[^\]]*\]\([^)]*\)", lambda m: m.group(0).split("](")[0], text)
        for tok in re.findall(r"(?<![\w/-])([A-Z][A-Z0-9]{1,}(?:-[A-Z]{2,})?)(?![\w-])", text):
            if tok in known or tok in prefixes:
                continue
            if re.fullmatch(r"[A-Z]-?\d+", tok):
                continue
            undefined.setdefault(tok, set()).add(rel(f))
    for tok, where in sorted(undefined.items()):
        errors.append(f"undefined acronym '{tok}' in {', '.join(sorted(where))}")


SOURCE_CONTROL_IDS = expand_ids(
    "DEV-01..05 SCM-01..07 CICD-01..09 REG-01..07 CLD-01..10 API-01..03 "
    "MOB-01..04 AI-01..07 GOV-01..10 SOC-01..03"
)


def check_counts(roles: set[str], controls: dict[str, dict]) -> None:
    paper = (ROOT / "WHITEPAPER.md").read_text()
    n_controls = len(controls)
    for cid in SOURCE_CONTROL_IDS:
        if cid not in controls:
            errors.append(f"model/controls.md: source control {cid} is missing")
    n_source = len(SOURCE_CONTROL_IDS)
    n_added = n_controls - n_source
    if f"{n_source} source controls" not in paper or f"{n_added} labeled additions" not in paper:
        errors.append(f"WHITEPAPER.md: source/added split does not match catalog ({n_source}/{n_added})")
    if f"**{n_controls}**" not in paper or f"{n_controls} controls" not in paper:
        errors.append(f"WHITEPAPER.md: control total does not match catalog ({n_controls})")
    if f"{len(roles)} roles" not in paper and f"{len(roles)} capability roles" not in paper:
        errors.append(f"WHITEPAPER.md: role count does not match catalog ({len(roles)})")
    print(f"roles={len(roles)} controls={n_controls} source={n_source} added={n_added}")


def main() -> int:
    files = markdown_files()
    roles, _ = load_roles()
    controls = load_controls(roles)
    check_links(files)
    check_examples(controls)
    check_registers(files)
    check_diagrams()
    check_neutrality(files)
    check_acronyms(files, roles, controls)
    check_counts(roles, controls)
    for w in warnings:
        print(f"WARN  {w}")
    for e in errors:
        print(f"ERROR {e}")
    print(f"\n{len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
