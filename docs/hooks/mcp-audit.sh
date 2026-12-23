#!/usr/bin/env bash
# Opt-in audit log of MCP tool calls made from Claude Code (OWASP MCP08).
#
# Install as a PreToolUse hook (see README.md in this folder). It records
# every MCP call attempt, including ones you later deny, as one JSON line:
# time (UTC), session, tool name, and the tool input truncated to 2 KB.
# Tool responses are not logged: they hold attacker-controlled and
# sensitive data and can be large.
#
# The hook never blocks or changes a call: it prints nothing and always exits 0.
# Requires jq.

set -u
umask 077

log_dir="${SOC_TRIAGE_AUDIT_DIR:-${XDG_STATE_HOME:-$HOME/.local/state}/soc-triage}"
log_file="$log_dir/mcp-audit.jsonl"

mkdir -p "$log_dir" 2>/dev/null || exit 0
command -v jq >/dev/null 2>&1 || exit 0

jq -c '
  select((.tool_name // "") | startswith("mcp__"))
  | {
      ts: (now | todateiso8601),
      session: .session_id,
      event: .hook_event_name,
      tool: .tool_name,
      input: ((.tool_input // {}) | tojson | .[0:2048])
    }
' >> "$log_file" 2>/dev/null

exit 0
