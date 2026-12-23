---
name: investigate
description: Run a scoped, evidence-driven security investigation across the connected SOC platforms listed in org-context, by role (EDR, IdP, SSE, edge, CNAPP, SIEM, SaaS audit, email), with or without a platform skill, starting from seed entities such as a user, host, IP, domain, hash or cloud resource. Builds a UTC timeline, pivots between entities with a bounded budget, checks each attack stage, determines scope and produces an investigation report. Use for escalated alerts, multi-alert cases, suspected compromise, IoC sightings, or "investigate this user/host".
disallowed-tools: WebFetch
---

# Investigation

Apply every rule of the core `triage` skill. Load it first if needed. Triage
answers "is this real?"; investigation answers "what happened, how far did it
go, and is it still happening?".

## Set up the case

1. **Question.** Write the investigation question in one sentence (for
   example "Was jdoe's account used by someone else between 2026-03-01 and
   now, and what did they access?"). Confirm it with the analyst if unclear.
2. **Seeds.** List the seed entities with IDs, and the initial window
   (default: 7 days before the first known event to now).
3. **Tools.** List the connected, approved tools per capability (use the
   reviewed `~/.config/soc-triage/mcp-inventory.md` when it exists). Say which
   capabilities are missing; they become explicit gaps. Platforms that
   org-context does not list are not in use, not gaps.
4. **Budget.** Default: 2 pivot hops from the seeds, about 40 tool calls before
   the first checkpoint. Tell the analyst the plan before starting.

## Investigation loop

Repeat until a stop condition is met:

1. **Pick** the next entity from the queue (seeds first, then the most
   suspicious, then the most valuable assets).
2. **Collect** with the entity playbook in
   [references/entity-playbooks.md](references/entity-playbooks.md): only
   the checks that can change the answer.
3. **Timeline.** Add each relevant event (UTC, tool, entity, action, event ID,
   blocked or allowed) to the timeline.
4. **Pivot.** New entities linked by evidence (a host the user logged into, a
   domain the host resolved, an identity that changed a resource) join the
   queue with their hop count and the evidence that linked them. Entities
   beyond the hop limit are listed, not investigated.
5. **Update hypotheses.** Keep two or three explicit hypotheses with the
   evidence for and against each.
6. **Checkpoint** with the analyst when the budget is used, when a crown-jewel
   asset or privileged identity enters scope, or when evidence suggests an
   escalation trigger from the core skill (escalate at once for those).

## Coverage check

Before concluding, walk the stages in
[references/attack-stages.md](references/attack-stages.md) and mark each as
evidence found, checked and not found (with tool and window), or not checkable
(missing tool or retention). Gaps go into the report.

## Stop conditions

- The question is answered with independent evidence, and the scope is stable
  (the last round of pivots added nothing new); or
- remaining checks need tools, data or retention you do not have; or
- the analyst stops the investigation.

## Parallel work

For a large scope you may split read-only collection by vendor or entity into
subagents. Give each a structured brief (entities, IDs, window, questions,
query budget), keep them read-only, and have them return structured findings
with event IDs, never raw attacker text. Verify key findings yourself before
using them in the verdict.

## Known pitfalls

Before the verdict, check [references/gotchas.md](references/gotchas.md) and
any organization gotchas for this tool from the org knowledge pack (core
triage step 0).

## Output

- Containment and eradication plan: action cards per the core response gate,
  ordered by risk (for example revoke sessions, then contain hosts, then block
  indicators), each with impact and rollback.
- Report: [references/investigation-report.md](references/investigation-report.md).
- Hand indicators found during the investigation to `soc-triage:ioc` for a
  full sweep when there are more than a few.
