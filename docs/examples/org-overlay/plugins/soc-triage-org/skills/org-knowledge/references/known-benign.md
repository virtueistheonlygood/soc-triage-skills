# Known benign

Each entry needs conditions evidence can match, an owner and a review date.
Triage lowers likelihood only when **every** condition matches, cites the
entry, and never closes or suppresses on this basis.

## Entries

### KB-001: Vulnerability scanner sweeps

- **Activity:** port scans and web probes against internal ranges.
- **Conditions:** source host `scanner-example-01`; window Sunday 01:00 to 05:00 UTC; user agent of the approved scanner; targets inside the internal ranges only.
- **Not covered:** any authentication success, any traffic to the internet, activity outside the window.
- **Owner:** vulnerability management team
- **Review by:** 2027-06-30
