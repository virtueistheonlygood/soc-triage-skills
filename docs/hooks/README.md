# Optional MCP audit hook

`mcp-audit.sh` writes one JSON line per MCP tool call attempt to
`~/.local/state/soc-triage/mcp-audit.jsonl` (mode 0600). It addresses OWASP
MCP08 (lack of audit and telemetry) on the analyst's own machine.

The plugin does **not** install or enable this hook. A hook is code that runs
on your laptop on every tool call, so read the script (about 30 lines) and
enable it yourself only if you want it.

## Enable

```bash
mkdir -p ~/.local/share/soc-triage
cp docs/hooks/mcp-audit.sh ~/.local/share/soc-triage/
chmod 700 ~/.local/share/soc-triage/mcp-audit.sh
```

Add to `~/.claude/settings.json`:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "mcp__.*",
        "hooks": [
          { "type": "command", "command": "~/.local/share/soc-triage/mcp-audit.sh" }
        ]
      }
    ]
  }
}
```

The `mcp__.*` matcher also covers claude.ai connectors
(`mcp__claude_ai_...`) and servers bundled in plugins (`mcp__plugin_...`).

## What is logged

`ts`, `session`, `event`, `tool`, and `input` (the tool arguments, truncated to
2 KB). Queries can contain sensitive search terms, so treat the log as
sensitive. Set `SOC_TRIAGE_AUDIT_DIR` to change the location. Rotate or
forward it according to your organization's logging policy.

## Disable

Remove the hook entry from `settings.json`.
