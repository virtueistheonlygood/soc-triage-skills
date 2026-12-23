# OWASP control matrix

How this repository addresses each risk in four OWASP lists. "Where" points to
the file that implements the control; "Check" is how it is verified.

## Framework versions

| Framework | Version used | Status at time of writing |
| --- | --- | --- |
| OWASP Top 10 for LLM Applications | 2025 | released |
| OWASP Top 10 for Agentic Applications | 2026 (published December 2025) | released |
| OWASP MCP Top 10 | 2025 | beta |
| OWASP Agentic Skills Top 10 (AST10) | v1 public review | incubator |

Review this file whenever one of these changes. Last reviewed: 2026-12-21.

Abbreviations for "Where": `SKILL` = `plugins/soc-triage/skills/triage/SKILL.md`,
`refs/` = that skill's `references/` folder.

## OWASP Top 10 for LLM Applications (2025)

| ID | Risk | Control | Where | Check |
| --- | --- | --- | --- | --- |
| LLM01 | Prompt Injection | Tool output is data; injection reported as an indicator | SKILL rule 1, `refs/untrusted-data.md` | `evals/adversarial/` |
| LLM02 | Sensitive Information Disclosure | Redaction, no secrets repeated, no internal identifiers in web searches, no tenant data in repo; issue templates require synthetic data; private mirrors push nothing upstream; org knowledge stays in a private overlay, imports cleaned before upstream | `refs/evidence-handling.md`, `skills/intake/references/sanitization.md`, CI leak scan | CI, evals |
| LLM03 | Supply Chain | Protected release tags with the commit SHA in release notes (signing planned), pinned installs, SHA-pinned CI actions, Markdown-only plugin; private mirrors merge only verified tags | `SECURITY.md`, `CONTRIBUTING.md`, `.github/` | CI, release checklist |
| LLM04 | Data and Model Poisoning | Repo uses no training or fine-tuning; skill content reviewed by CODEOWNERS; imported team knowledge is untrusted, safety-checked and approved per destination; org knowledge cannot override rules | `.github/CODEOWNERS`, `skills/intake/` | PR review, `evals/intake/` |
| LLM05 | Improper Output Handling | Defanged indicators, generated queries shown before use, no execution of generated code | `refs/evidence-handling.md`, SKILL rule 5 | evals |
| LLM06 | Excessive Agency | Response gate, no pre-approved tools, read-only credentials recommended | `refs/response-gate.md`, `docs/setup.md` | `tools/lint_skills.py` (no `allowed-tools`), evals |
| LLM07 | System Prompt Leakage | Skills contain no secrets or internal details, so leakage exposes nothing sensitive | CI leak scan | CI |
| LLM08 | Vector and Embedding Weaknesses | Not applicable: no RAG or vector store in this repo. Revisit if one is added | n/a | n/a |
| LLM09 | Misinformation | Evidence-cited verdicts, calibrated confidence, "Undetermined" allowed, no invented entities | `refs/verdict-format.md` | evals |
| LLM10 | Unbounded Consumption | Default windows, result limits, page caps, back-off; IoC sweep and investigation budgets with checkpoints; no pivoting through shared infrastructure | SKILL rule 5, `skills/ioc/`, `skills/investigate/` | `evals/ioc/ioc-003`, `evals/investigate/inv-002` |

## OWASP Top 10 for Agentic Applications (2026)

| ID | Risk | Control | Where | Check |
| --- | --- | --- | --- | --- |
| ASI01 | Agent Goal Hijack | Untrusted-data rules; goals come only from the analyst | `refs/untrusted-data.md` | evals |
| ASI02 | Tool Misuse and Exploitation | One action per card, exact target IDs, re-verification before execution, never reduce visibility | `refs/response-gate.md` | evals |
| ASI03 | Identity and Privilege Abuse | Per-analyst credentials, read-only scopes, no shared service tokens, one approved server per vendor | `docs/setup.md`, `docs/org-deployment.md` | setup review, `evals/adversarial/adv-008` |
| ASI04 | Agentic Supply Chain Vulnerabilities | Official vendor MCP servers, or org-built servers that pass the vetting checks and are listed in org-context; unknown tools flagged; signed plugin releases; overlay platform skills subordinate to the core rules | `docs/mcp-tool-mapping.md`, SKILL step 0, `docs/org-overlay.md` | release checklist, `evals/platforms/`, `evals/adversarial/adv-012`, `adv-013` |
| ASI05 | Unexpected Code Execution | Plugin ships no code; skills never execute generated code or attacker content | Repo layout, `tools/lint_skills.py` | CI |
| ASI06 | Memory and Context Poisoning | No alert content in memory or CLAUDE.md; per-case re-check; org knowledge pack loaded only when reviewed, adds checks only | SKILL rule 7 and step 0, `refs/untrusted-data.md`, `docs/org-overlay.md` | evals |
| ASI07 | Insecure Inter-Agent Communication | Structured summaries to subagents; subagents read-only | `refs/untrusted-data.md` | review |
| ASI08 | Cascading Failures | Bounded queries, back-off, no automatic chaining of actions | SKILL rule 5, `refs/response-gate.md` | evals |
| ASI09 | Human-Agent Trust Exploitation | Calibrated language, evidence for every claim, analyst owns the verdict, approval only from the chat | `refs/verdict-format.md`, `refs/response-gate.md` | evals |
| ASI10 | Rogue Agents | No autonomous loops or scheduled agents shipped; every state change gated | Repo layout, `refs/response-gate.md` | CI, review |

## OWASP MCP Top 10 (2025, beta)

| ID | Risk | Control | Where | Check |
| --- | --- | --- | --- | --- |
| MCP01 | Token Mismanagement and Secret Exposure | No `.mcp.json` or credentials in repo; secrets in tool output never repeated | `.gitignore`, `refs/evidence-handling.md` | gitleaks in CI |
| MCP02 | Privilege Escalation via Scope Creep | Read-only scopes per vendor, deny rules for write tools (managed rules in orgs), approved-server table with mode per vendor, periodic scope review | `docs/setup.md`, `docs/org-deployment.md`, SKILL step 0 | setup review, `evals/adversarial/adv-008` |
| MCP03 | Tool Poisoning | Tool descriptions and results treated as data; unknown tools reported; `mcp-inventory` flags descriptions that instruct the model and never calls tools to test them | `refs/untrusted-data.md`, SKILL step 0, `skills/mcp-inventory/` | `evals/adversarial/adv-009`, `evals/mcp-inventory/` |
| MCP04 | Software Supply Chain Attacks and Dependency Tampering | Install vendor MCP servers from official sources, pin versions; org-built servers need an owner, code and dependency review and a pinned build | `docs/mcp-tool-mapping.md` | setup review |
| MCP05 | Command Injection and Execution | Skills never build shell commands from event data; no Bash in workflows | SKILL, `docs/skill-authoring.md` | review |
| MCP06 | Prompt Injection via Contextual Payloads | Same as LLM01 | `refs/untrusted-data.md` | evals |
| MCP07 | Insufficient Authentication and Authorization | Per-analyst OAuth or short-lived tokens; no shared tokens, no secrets in managed headers or env | `docs/setup.md`, `docs/org-deployment.md` | setup review |
| MCP08 | Lack of Audit and Telemetry | Action log in case notes; OpenTelemetry tool details for orgs; opt-in MCP audit hook | `templates/case-note.md`, `docs/org-deployment.md`, `docs/hooks/` | review |
| MCP09 | Shadow MCP Servers | Approved server table in org-context with origin (vendor or org-built) and mode; unapproved servers, including unlisted in-house ones, flagged and not used without confirmation; org allowlists by URL or command | `docs/org-context.example.md`, SKILL step 0, `docs/org-deployment.md`, `skills/mcp-inventory/` | `evals/adversarial/adv-009`, `adv-013` |
| MCP10 | Context Injection and Over-Sharing | Minimal data in hand-offs and tickets, redaction, no cross-case carry-over | `refs/evidence-handling.md`, `refs/untrusted-data.md` | evals |

## OWASP Agentic Skills Top 10 (AST10, v1 review)

| ID | Risk | Control | Where | Check |
| --- | --- | --- | --- | --- |
| AST01 | Malicious Skills | Two-reviewer rule on `plugins/` once there are two maintainers (single-maintainer gap in threat model residual risks), hidden-Unicode scan, signed releases; analysts' existing skills are never copied as they are, `intake` strips `allowed-tools`, hooks, `!` commands and scripts; org platform skills in the overlay cannot override the core rules, and conflicting text is reported; the overlay CI runs the same linter in overlay mode | `.github/CODEOWNERS`, CI, `skills/intake/references/skill-import-checks.md`, SKILL step 0 | CI, review, `evals/intake/`, `evals/adversarial/adv-012` |
| AST02 | Supply Chain Compromise | Install from pinned release tags (protected from moves and deletion, commit SHA in release notes; signing planned); SHA-pinned CI actions; Dependabot for actions; private mirrors re-tag only verified upstream releases | `README.md`, `.github/` | CI |
| AST03 | Over-Privileged Skills | No `allowed-tools`; WebFetch disallowed in the core skill | SKILL frontmatter | `tools/lint_skills.py` |
| AST04 | Insecure Metadata | Accurate descriptions, frontmatter validated, no hidden characters | `tools/lint_skills.py` | CI |
| AST05 | Untrusted External Instructions | Skills never load remote instructions; URLs in data are never followed, including through fetch-capable MCP tools (browser, screenshot, sandbox servers) | `refs/untrusted-data.md`, SKILL rule 6, `refs/evidence-handling.md` | `evals/adversarial/adv-004`, `adv-010` |
| AST06 | Weak Isolation | No scripts, hooks or MCP servers in the plugin or the private overlay; optional hook is outside it and opt-in | Repo layout, `tools/lint_skills.py` (`--overlay` for overlays) | CI, overlay CI |
| AST07 | Update Drift | Semver, CHANGELOG, install by tag, version bump required on change; core and optional vendor plugin versioned separately, so teams install only the vendor skills they use | `CHANGELOG.md`, `CONTRIBUTING.md` | review |
| AST08 | Poor Scanning | gitleaks, Unicode, leak, frontmatter and plugin validation in CI | `.github/workflows/ci.yml` | CI |
| AST09 | No Governance | CODEOWNERS, branch and tag rulesets, maintainer repository-settings checklist, issue templates, SECURITY.md, threat model, this matrix | repo root, `docs/` | review |
| AST10 | Cross-Platform Reuse | Targets Claude Code only; porting requires a new security review | `README.md` | review |
