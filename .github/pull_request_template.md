## What and why

<!-- One or two sentences. Link an issue if there is one. -->

## Security checklist

- [ ] Examples use synthetic data only (example domains, documentation IP ranges, made-up IDs).
- [ ] No tenant names, internal URLs, hostnames, customer data or real IOCs.
- [ ] No executable code, hooks, MCP server definitions or `allowed-tools` under `plugins/`.
- [ ] Any new state-changing action is in `response-actions.md`, marked APPROVAL REQUIRED, with rollback.
- [ ] Queries have a time window and a result limit.
- [ ] Skill changes bump the version in the changed plugin's `.claude-plugin/plugin.json` and add a CHANGELOG entry.
- [ ] New or changed behavior has eval cases, including adversarial ones where relevant.
- [ ] `docs/owasp-mapping.md` updated if a control changed.
