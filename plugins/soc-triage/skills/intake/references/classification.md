# Classification and destinations

## Classes

| Class | Test | Destination |
| --- | --- | --- |
| **generic** | True for any organization using the tool; still meaningful after removing all org names, hosts, IPs, people and tenant details | public repository (local clone), after cleaning |
| **org** | Depends on this organization: its hosts, domains, accounts, tenant configuration, tooling, processes, contacts, known-benign activity, history | private org knowledge pack |
| **duplicate** | Already covered by an existing entry with the same lesson | merge any new detail into the existing entry; no new entry |
| **conflict** | Contradicts an existing repository entry or another imported item | both versions to a human, with a recommendation |
| **rejected** | Unsafe, secret-bearing, unverifiable or wrong | not written; reason in the report |

When an item has both parts (a generic lesson plus org details), split it:
the lesson upstream, the details in the org pack, linked by gotcha ID.

## Where each kind of item goes

| Item | Public repository | Org knowledge pack |
| --- | --- | --- |
| Pitfall or lesson learned | `plugins/<plugin>/skills/<skill>/references/gotchas.md` (`G-` entry) | `gotchas.md` (`O-` entry) |
| Alert or event pattern and its checks | `plugins/soc-triage-vendors/skills/<vendor>/references/alert-types.md` | `runbooks.md` section for the org-specific detection |
| Query | `plugins/soc-triage-vendors/skills/<vendor>/references/queries.md` with placeholders | `runbooks.md` with real field names, indexes or datasets |
| Response procedure | `plugins/soc-triage-vendors/skills/<vendor>/references/response-actions.md` | `runbooks.md` (who approves, which team acts) |
| Known benign activity | none | `known-benign.md` with conditions |
| Escalation contacts, SLAs, approved servers, crown jewels | none | `org-context.md` |
| Report or ticket format | `plugins/soc-triage/skills/triage/templates/` if generic | org template in the pack |
| Whole imported skill overlapping a repository skill | merged into that skill's references, not a second skill | org parts in the pack |
| Whole imported skill with no repository equivalent | proposed new skill in house format (see `docs/skill-authoring.md`) or an org skill in the overlay plugin | org skill in the overlay plugin |

## Known-benign entries

A known-benign entry must state conditions that evidence can match (entity,
activity, time pattern, source, change ticket) and an owner and review date.
Triage may lower likelihood when **all** conditions match and cites the entry;
it never closes or suppresses an alert on that basis, and a partial match
gets full triage.

## Conflicts

Show the repository text, the imported text, the evidence for each, and a
recommendation. Typical outcomes: keep the repository text and add the
imported case as a gotcha; replace the repository text through a reviewed pull
request; keep the imported version only in the org pack because it reflects
the org's configuration.
