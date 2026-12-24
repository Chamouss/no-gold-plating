#!/usr/bin/env python3
"""Validate the no-gold-plating repo. No dependencies beyond Python 3.9+.

Checks:
  1. Every skills/*/SKILL.md follows the Agent Skills spec (agentskills.io).
  2. The 7 rule titles match across AGENTS.md, llms.txt, README.md and the Cursor rule.
  3. Relative links in Markdown files point at files that exist.
  4. SVG files are well-formed XML.
  5. No em dashes anywhere (house style).

Usage:
  python3 scripts/validate.py                 run all checks
  python3 scripts/validate.py --extract-mermaid DIR
                                              also write every ```mermaid block to DIR/*.mmd
"""
from __future__ import annotations

import argparse
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", "node_modules"}
ALLOWED_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
RULE_RE = re.compile(r"^\s*\d\.\s+\*\*([^*]+?)\*\*", re.M)
LINK_RE = re.compile(r"\]\(([^)\s]+)\)")
EM_DASH = "\u2014"

errors: list[str] = []


def fail(path: Path | str, msg: str) -> None:
    rel = path.relative_to(ROOT) if isinstance(path, Path) else path
    errors.append(f"{rel}: {msg}")


def repo_files(*suffixes: str) -> list[Path]:
    out = []
    for p in ROOT.rglob("*"):
        if p.is_file() and not (SKIP_DIRS & set(p.relative_to(ROOT).parts)):
            if not suffixes or p.suffix in suffixes or p.name in suffixes:
                out.append(p)
    return sorted(out)


def parse_frontmatter(text: str) -> dict[str, str] | None:
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end == -1:
        return None
    fields: dict[str, str] = {}
    current = None
    for line in text[4:end].splitlines():
        if not line.strip():
            continue
        if line.startswith((" ", "\t")):
            if current is None:
                return None
            continue  # nested value (metadata map)
        key, sep, value = line.partition(":")
        if not sep:
            return None
        current = key.strip()
        value = value.strip()
        quoted = len(value) >= 2 and value[0] == value[-1] and value[0] in "'\""
        if value and not quoted and (": " in value or " #" in value or value[0] in "[]{}&*!|>%@`'\""):
            raise ValueError(f"'{current}' needs quotes: YAML cannot parse an unquoted value containing ': ' or ' #' or starting with a special character")
        fields[current] = value[1:-1] if quoted else value
    return fields


def check_skills() -> None:
    skill_dirs = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
    if not skill_dirs:
        fail("skills/", "no skills found")
    for d in skill_dirs:
        f = d / "SKILL.md"
        if not f.exists():
            fail(d, "missing SKILL.md")
            continue
        text = f.read_text(encoding="utf-8")
        try:
            fm = parse_frontmatter(text)
        except ValueError as e:
            fail(f, str(e))
            continue
        if fm is None:
            fail(f, "missing or malformed YAML frontmatter")
            continue
        for key in fm:
            if key not in ALLOWED_FIELDS:
                fail(f, f"unknown frontmatter field '{key}'")
        name = fm.get("name", "")
        desc = fm.get("description", "")
        if not name:
            fail(f, "frontmatter 'name' is required")
        elif len(name) > 64 or not NAME_RE.match(name):
            fail(f, f"invalid name '{name}' (lowercase letters, digits, single hyphens, max 64)")
        elif name != d.name:
            fail(f, f"name '{name}' must match directory '{d.name}'")
        if not desc:
            fail(f, "frontmatter 'description' is required")
        elif len(desc) > 1024:
            fail(f, f"description is {len(desc)} chars (max 1024)")
        if "compatibility" in fm and not 1 <= len(fm["compatibility"]) <= 500:
            fail(f, "compatibility must be 1-500 chars")
        if text.count("\n") > 500:
            fail(f, "SKILL.md should stay under 500 lines")


def rule_titles(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    start = text.find("7 rules")
    if start == -1:
        start = 0
    return RULE_RE.findall(text[start:])[:7]


def check_rules_in_sync() -> None:
    canon = rule_titles(ROOT / "AGENTS.md")
    if len(canon) != 7:
        fail(ROOT / "AGENTS.md", f"expected 7 numbered rules, found {len(canon)}")
        return
    for rel in ("llms.txt", "README.md", ".cursor/rules/no-gold-plating.mdc"):
        p = ROOT / rel
        if not p.exists():
            fail(rel, "missing")
            continue
        got = rule_titles(p)
        if got != canon:
            fail(p, f"rule titles differ from AGENTS.md: {got}")


def slugs(path: Path) -> set[str]:
    """GitHub-style heading anchors for a Markdown file."""
    out: set[str] = set()
    seen: dict[str, int] = {}
    text = re.sub(r"```.*?```", "", path.read_text(encoding="utf-8"), flags=re.S)
    for h in re.findall(r"^#{1,6}\s+(.+?)\s*#*$", text, flags=re.M):
        h = re.sub(r"[`*_]|<[^>]+>", "", h)
        h = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", h)
        slug = re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-")
        n = seen.get(slug, 0)
        seen[slug] = n + 1
        out.add(slug if n == 0 else f"{slug}-{n}")
    return out


def check_anchor(f: Path, target_file: Path, anchor: str, raw: str) -> None:
    if target_file.suffix in (".md", ".mdc") and target_file.is_file() and anchor not in slugs(target_file):
        fail(f, f"broken anchor: {raw}")


def check_links() -> None:
    for f in repo_files(".md", ".mdc", "llms.txt"):
        text = f.read_text(encoding="utf-8")
        text = re.sub(r"```.*?```", "", text, flags=re.S)  # ignore code blocks
        for target in LINK_RE.findall(text):
            if re.match(r"^[a-z]+:", target):
                continue
            path, _, anchor = target.partition("#")
            dest = (f.parent / path).resolve() if path else f
            if not dest.exists():
                fail(f, f"broken link: {target}")
            elif anchor:
                check_anchor(f, dest, anchor, target)
        for anchor in re.findall(r'href="#([^"]+)"', text):
            check_anchor(f, f, anchor, "#" + anchor)
        for src in re.findall(r'(?:src|srcset)="([^"]+)"', text):
            if not re.match(r"^[a-z]+:", src) and not (f.parent / src).resolve().exists():
                fail(f, f"missing image: {src}")


def check_svgs() -> None:
    for f in repo_files(".svg"):
        try:
            ET.parse(f)
        except ET.ParseError as e:
            fail(f, f"invalid SVG: {e}")


def check_no_em_dash() -> None:
    for f in repo_files():
        try:
            text = f.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for i, line in enumerate(text.splitlines(), 1):
            if EM_DASH in line:
                fail(f, f"line {i}: em dash found (house style: use a colon, comma, or period)")


def extract_mermaid(out_dir: Path) -> int:
    out_dir.mkdir(parents=True, exist_ok=True)
    count = 0
    for f in repo_files(".md"):
        blocks = re.findall(r"```mermaid\n(.*?)```", f.read_text(encoding="utf-8"), flags=re.S)
        for i, block in enumerate(blocks, 1):
            slug = str(f.relative_to(ROOT)).replace("/", "__").replace(".md", "")
            (out_dir / f"{slug}__{i}.mmd").write_text(block, encoding="utf-8")
            count += 1
    return count


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--extract-mermaid", metavar="DIR", type=Path)
    args = ap.parse_args()

    check_skills()
    check_rules_in_sync()
    check_links()
    check_svgs()
    check_no_em_dash()

    if args.extract_mermaid:
        n = extract_mermaid(args.extract_mermaid)
        print(f"Extracted {n} Mermaid diagrams to {args.extract_mermaid}")

    if errors:
        print(f"FAIL: {len(errors)} problem(s)")
        for e in errors:
            print(f"  - {e}")
        return 1
    skills = len([p for p in (ROOT / "skills").iterdir() if p.is_dir()])
    print(f"OK: {skills} skills valid, rules in sync, links resolve, SVGs well-formed, no em dashes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
