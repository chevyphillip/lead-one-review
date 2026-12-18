# Shared context for [confirmed feature or issue]

Use one project copy per review. The lead owns updates. Use references to approved evidence and field names in place of raw data.

## Active summary

- Current state: [Intake, mapping, blind review wave, reconciliation, or complete]
- Open decisions: [Pending owner scope, budget, or blocker decision]
- Next actions: [Smallest concrete next step]
- Handoff links: [References to prior revisions and submitted handoffs]

## Frozen scope

| Field | Value |
|---|---|
| Owner and decision | [Who will use the map and why] |
| Original request | [Short neutral summary or reference to the owner's first description] |
| Confirmed scope | [Feature or issue · start event → last in-scope result] |
| Owner confirmation | [Scope revision and reference to the confirming answer] |
| Exclusions | [Adjacent components or data outside scope] |
| Baseline revision | [Commit or export revision] |
| Allowed work and limits | [Permitted reads, time, spend, total session budget, and peak concurrent slots] |
| Run and scope revision | [Run ID, scope revision and date] |

## Run readiness

| Field | Record before reviewer dispatch |
|---|---|
| Execution context | [Host and OS · effective user · local time with UTC offset · applicable host constraints] |
| Capability inventory | [Catalog reference or names · missing capabilities · approved role tools and skills] |
| Supervision and isolation | [lead-led or external · enforced, packet, or policy-only] |
| Dispatch and watcher | [Role → session ID, provider instance, model, effort, source · watcher ack · watcher ledger path] |
| Block or resume | [Role · status category · safe checkpoint · decision and receipt · owner if held] |

## Frozen evidence index

| Source ID | Approved artifact and locator | Commit or digest | Evidence type and coverage |
|---|---|---|---|
| [S01] | [Relative path or redacted record set] | [Pinned version] | [Design, implementation, test definition, or saved run] |

## Feature map

Publish the editable Mermaid diagram here after intake. Label each connection with its evidence row ID. Include a legend for the trust boundaries and review states.

## Evidence

| ID and claim | Original source and locator | Independent source or method and locator | Reviewer IDs and handoff refs | State and proof limit |
|---|---|---|---|---|
| [E01 · connection or control] | [Source ID and lines or record ID] | [Source ID and lines or record ID, method] | [Pair and their two references] | [open, supported, verified, or disputed · limit] |

## Progress and decisions

- Blind handoffs received from distinct reviewers: 0 of 10.
- Active map revision: [revision and last update].
- Open question or disagreement: [row ID, missing evidence, next action, owner].
- Owner decision: [decision the evidence supports and remaining limits].
- Earlier snapshots: [reference and reason for revision].
