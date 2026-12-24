#!/usr/bin/env python3
"""Repository linter for soc-triage-skills.

Checks (OWASP AST03, AST04, AST06, AST08, LLM02, MCP01):
  1. Skill frontmatter: name, description, no allowed-tools, size limits.
  2. Relative links in skill Markdown resolve.
  3. The plugin directory contains only Markdown and the plugin manifest
     (no scripts, hooks, MCP servers or binaries).
  4. No invisible or bidirectional-control Unicode in any text file.
  5. No real-looking emails or IP addresses outside documentation ranges.
  6. Optional local denylist (.leak-denylist, gitignored) of org-specific terms.
  7. JSON manifests parse; plugin version is semver.
  8. Gotcha entries follow the shared format; no org-scoped entries in the
     public plugin (LLM02, AST08).
  9. Optional team denylist kept outside the repository (--denylist FILE).

Plugins checked: every local plugin source in .claude-plugin/marketplace.json,
or the ones given with --plugin.

--overlay lints a private org overlay (see docs/customizing.md). Checks 1 to 4,
7 and the gotcha format still apply; org-scoped (O-) gotchas are allowed in
the plugin, and the email and IP leak scan is skipped because an overlay is
meant to hold internal values. Denylists still apply when present.

Standard library only. Python 3.10+.
"""

from __future__ import annotations

import argparse
import ipaddress
import json
import re
import sys
from pathlib import Path

_ap = argparse.ArgumentParser(description="soc-triage-skills repository linter")
_ap.add_argument("root", nargs="?", default=str(Path(__file__).resolve().parent.parent))
_ap.add_argument("--denylist", help="extra denylist file kept outside the repository")
_ap.add_argument("--plugin", action="append", metavar="DIR",
                 help="plugin directory relative to the root (repeatable); default: local sources in marketplace.json")
_ap.add_argument("--overlay", action="store_true",
                 help="lint a private org overlay: allow O- gotchas, skip the email and IP leak scan")
ARGS = _ap.parse_args()
ROOT = Path(ARGS.root).resolve()
MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"


def find_plugins() -> list[Path]:
    if ARGS.plugin:
        return [(ROOT / d).resolve() for d in ARGS.plugin]
    try:
        data = json.loads(MARKETPLACE.read_text(encoding="utf-8"))
        found = [(ROOT / e["source"]).resolve() for e in data.get("plugins", [])
                 if isinstance(e.get("source"), str) and e["source"].startswith("./")]
    except (OSError, json.JSONDecodeError, KeyError, TypeError):
        found = []
    return found or [ROOT / "plugins" / "soc-triage"]


PLUGINS = find_plugins()

TEXT_SUFFIXES = {".md", ".json", ".yml", ".yaml", ".py", ".sh", ".txt", ""}
SKIP_DIRS = {".git", "node_modules", "__pycache__"}
PLUGIN_ALLOWED = {".md"}
PLUGIN_ALLOWED_FILES = {pl / ".claude-plugin" / "plugin.json" for pl in PLUGINS}

MAX_SKILL_LINES = 200
MAX_DESCRIPTION = 1024
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+(-[0-9A-Za-z.-]+)?$")

# Zero-width, bidi controls, invisible operators, BOM, soft hyphen, tag chars.
HIDDEN_RE = re.compile(
    "[\u00ad\u200b-\u200f\u202a-\u202e\u2060-\u2064\u2066-\u2069\ufeff\U000e0000-\U000e007f]"
)

EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@((?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,})\b")
ALLOWED_EMAIL_DOMAINS = re.compile(r"(^|\.)(example\.(com|org|net)|example|anthropic\.com)$", re.I)
IPV4_RE = re.compile(r"(?<![\d.])(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})(?![\d.])")
ALLOWED_NETS = [
    ipaddress.ip_network(n)
    for n in ("192.0.2.0/24", "198.51.100.0/24", "203.0.113.0/24", "127.0.0.0/8", "0.0.0.0/32")
]

# Eval cases (any evals/ folder) may use RFC 1918 addresses to test internal-range filtering.
EVAL_EXTRA_NETS = [ipaddress.ip_network(n) for n in ("10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16")]

errors: list[str] = []


def err(path: Path, msg: str, line: int | None = None) -> None:
    try:
        rel = path.relative_to(ROOT)
    except ValueError:
        rel = path
    loc = f"{rel}:{line}" if line else str(rel)
    errors.append(f"{loc}: {msg}")


def err_rel(path: Path) -> Path:
    try:
        return path.relative_to(ROOT)
    except ValueError:
        return path


def iter_files():
    for p in ROOT.rglob("*"):
        if p.is_file() and not any(part in SKIP_DIRS for part in p.relative_to(ROOT).parts):
            yield p


def parse_frontmatter(text: str) -> dict[str, str] | None:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    fm: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return fm
        m = re.match(r"^([A-Za-z][\w-]*):\s*(.*)$", line)
        if m:
            fm[m.group(1)] = m.group(2).strip().strip('"').strip("'")
    return None


def in_plugin(p: Path) -> bool:
    return any(pl in p.parents for pl in PLUGINS)


def plugin_files(pattern: str):
    for pl in PLUGINS:
        yield from pl.rglob(pattern)


def check_skills() -> None:
    for pl in PLUGINS:
        if not (pl / ".claude-plugin" / "plugin.json").is_file():
            err(pl, "not a plugin: .claude-plugin/plugin.json not found")
    skills = sorted(s for pl in PLUGINS for s in pl.glob("skills/*/SKILL.md"))
    if not skills:
        err(ROOT, "no skills found under <plugin>/skills/*/SKILL.md")
    for skill in skills:
        text = skill.read_text(encoding="utf-8")
        fm = parse_frontmatter(text)
        if fm is None:
            err(skill, "missing or unterminated YAML frontmatter (must start on line 1)")
            continue
        name = fm.get("name", "")
        if not NAME_RE.match(name):
            err(skill, f"name '{name}' must be kebab-case")
        if name != skill.parent.name:
            err(skill, f"name '{name}' must match folder '{skill.parent.name}'")
        desc = fm.get("description", "")
        if not desc:
            err(skill, "description is required")
        elif len(desc) > MAX_DESCRIPTION:
            err(skill, f"description is {len(desc)} chars (max {MAX_DESCRIPTION})")
        if "allowed-tools" in fm:
            err(skill, "allowed-tools is not permitted: skills pre-approve no tools (AST03)")
        for key in ("hooks", "shell"):
            if key in fm:
                err(skill, f"frontmatter '{key}' is not permitted in this plugin (AST06)")
        n = text.count("\n") + 1
        if n > MAX_SKILL_LINES:
            err(skill, f"{n} lines (max {MAX_SKILL_LINES}); move detail to references/")


LINK_RE = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")


def check_links() -> None:
    for md in plugin_files("*.md"):
        for i, line in enumerate(md.read_text(encoding="utf-8").splitlines(), 1):
            for target in LINK_RE.findall(line):
                if re.match(r"^[a-z]+:", target):
                    continue
                if not (md.parent / target).resolve().exists():
                    err(md, f"broken relative link: {target}", i)


def check_plugin_contents() -> None:
    for p in plugin_files("*"):
        if not p.is_file() or p in PLUGIN_ALLOWED_FILES:
            continue
        if p.suffix not in PLUGIN_ALLOWED:
            err(p, "only Markdown is allowed in the plugin (no code, hooks, MCP or binaries) (AST06)")
        if p.stat().st_mode & 0o111:
            err(p, "file is executable; plugin files must not be")


def load_denylist() -> list[str]:
    terms: list[str] = []
    files = [ROOT / ".leak-denylist"]
    if ARGS.denylist:
        extra = Path(ARGS.denylist).expanduser()
        if not extra.exists():
            err(ROOT, f"denylist file not found: {ARGS.denylist}")
        files.append(extra)
    for f in files:
        if f.exists():
            terms += [t.strip().lower() for t in f.read_text(encoding="utf-8").splitlines()
                      if t.strip() and not t.startswith("#")]
    return terms


GOTCHA_HEAD_RE = re.compile(r"^### (.*)$")
GOTCHA_ID_RE = re.compile(r"^([GO])-[A-Z]+-\d{3}: \S")
GOTCHA_FIELDS = ("Symptom", "Cause", "Check", "Verdict impact", "Scope", "Source", "Added")


def check_gotchas() -> None:
    seen: dict[str, Path] = {}
    for p in iter_files():
        if p.name != "gotchas.md":
            continue
        plugin = in_plugin(p)
        public = plugin and not ARGS.overlay
        lines = p.read_text(encoding="utf-8").splitlines()
        in_fence = False
        entries: list[tuple[int, str, list[str]]] = []
        for i, line in enumerate(lines, 1):
            if line.startswith("```") or line.startswith("~~~"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            m = GOTCHA_HEAD_RE.match(line)
            if m:
                entries.append((i, m.group(1), []))
            elif line.startswith("## ") or line.startswith("# "):
                entries.append((i, "", []))  # section break, not an entry
            elif entries:
                entries[-1][2].append(line)
        for i, head, body in entries:
            if not head:
                continue
            m = GOTCHA_ID_RE.match(head)
            if not m:
                err(p, f"gotcha heading must be 'G-AREA-NNN: title' or 'O-AREA-NNN: title': {head}", i)
                continue
            gid = head.split(":", 1)[0]
            if plugin:
                if gid in seen:
                    err(p, f"duplicate gotcha ID {gid} (also in {seen[gid].relative_to(ROOT)})", i)
                seen[gid] = p
            text = "\n".join(body)
            for field in GOTCHA_FIELDS:
                if f"- **{field}:**" not in text:
                    err(p, f"gotcha {gid} is missing '{field}'", i)
            scope = re.search(r"- \*\*Scope:\*\* *(\w+)", text)
            scope_v = scope.group(1) if scope else ""
            if scope_v not in ("generic", "org"):
                err(p, f"gotcha {gid} scope must be generic or org", i)
            elif (m.group(1) == "G") != (scope_v == "generic"):
                err(p, f"gotcha {gid}: G- IDs are generic, O- IDs are org", i)
            if public and (m.group(1) == "O" or scope_v == "org"):
                err(p, f"gotcha {gid}: org-scoped entries belong in the private overlay, not the public plugin (LLM02)", i)
    if ARGS.overlay:
        return
    for p in plugin_files("*.md"):
        for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if re.search(r"\*\*Scope:\*\* *org\b", line):
                err(p, "org-scoped content in the public plugin (LLM02)", i)


def check_text_files() -> None:
    deny = load_denylist()
    for p in iter_files():
        nets = ALLOWED_NETS + (EVAL_EXTRA_NETS if "evals" in p.relative_to(ROOT).parts else [])
        is_self = p.resolve() == Path(__file__).resolve()  # defines the patterns; Unicode check still applies
        if p.suffix not in TEXT_SUFFIXES or p.name == ".leak-denylist":
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            err(p, "not valid UTF-8")
            continue
        for i, line in enumerate(text.splitlines(), 1):
            m = HIDDEN_RE.search(line)
            if m:
                err(p, f"hidden/bidi Unicode U+{ord(m.group()):04X} (AST04)", i)
            if is_self:
                continue
            low = line.lower()
            for term in deny:
                if term in low:
                    err(p, f"denylisted term: {term}", i)
            if ARGS.overlay:
                continue
            for em in EMAIL_RE.finditer(line):
                if not ALLOWED_EMAIL_DOMAINS.search(em.group(1)):
                    err(p, f"email outside example domains: {em.group(0)}", i)
            for ip in IPV4_RE.finditer(line):
                octets = [int(x) for x in ip.groups()]
                if any(o > 255 for o in octets):
                    continue
                addr = ipaddress.ip_address(".".join(map(str, octets)))
                if not any(addr in n for n in nets):
                    err(p, f"IP outside documentation ranges: {addr}", i)


def check_manifests() -> None:
    for p in [MARKETPLACE] + [pl / ".claude-plugin" / "plugin.json" for pl in PLUGINS]:
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as e:
            err(p, f"invalid JSON: {e}")
            continue
        if p.name == "plugin.json" and not SEMVER_RE.match(str(data.get("version", ""))):
            err(p, "version must be semver (X.Y.Z)")
    bad = [ROOT / ".mcp.json"] + [pl / n for pl in PLUGINS for n in (".mcp.json", "hooks")]
    for b in bad:
        if b.exists():
            err(b, "MCP configs and hooks must not be committed (MCP01, AST06)")


def main() -> int:
    check_skills()
    check_links()
    check_plugin_contents()
    check_text_files()
    check_manifests()
    check_gotchas()
    for e in errors:
        sys.stdout.write(f"ERROR {e}\n")
    mode = "overlay" if ARGS.overlay else "public"
    names = ", ".join(str(err_rel(pl)) for pl in PLUGINS)
    sys.stdout.write(f"lint_skills ({mode}; {names}): {len(errors)} error(s)\n")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
