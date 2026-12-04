# Potential workflow

The owner brings one feature or issue to the lead. This proposed sequence shows when the owner decides, what reviewers receive, and how their evidence reaches the final map.

```mermaid
flowchart TD
    pre["Discover tools and skills, then report host, user, and local time"] --> issue["Owner describes the feature or issue"]
    issue --> scope{"Owner confirms the scope?"}
    scope -->|Revise| revise["Lead restates the corrected boundary"]
    revise --> scope
    scope -->|Confirm| kickoff["Lead writes the kickoff and pins the inputs"]
    kickoff --> watch["Lead pins role settings and starts the watcher"]
    watch --> caido["Setup agent verifies the dedicated Caido project and capture status"]
    caido --> map["Owner sees the draft feature map"]
    map --> reviews["Five blind pairs examine the original evidence"]
    reviews --> reconcile["Lead checks the claims and updates the map"]
    reconcile --> decision["Owner decides or requests more evidence"]
```

## What each participant receives

| Participant | Handoff |
|---|---|
| Owner | The scope question, draft feature map, progress in the shared record, and final evidence for a decision. |
| Each reviewer | One neutral question, the confirmed boundary, and its approved inputs. Peer conclusions stay private until submissions close. |
| Lead | Ten distinct handoffs, each with an observation, method, source locator, contrary evidence if present, and proof limits. |
| Caido setup agent | Engagement ID, permitted instance, project binding, and approved route list. It returns a history locator and capture receipts. |
| Watcher | Session bindings, model settings, budget status, lifecycle events, and safe checkpoint references. It reports holds and bounded continuations. |

The lead posts completion counts as reviewers return. After blind submissions close, the lead checks each cited source and updates the evidence rows. A claim reaches **verified** when a different reviewer corroborates it through an independent method. Conflicts stay **disputed**. Missing evidence stays **open**. A run with fewer than ten completed handoffs is **incomplete**.

The lead records what the owner can decide and the smallest next action for each material gap. The [main prompt](../lead-one.md#assign-ten-distinct-subagents) defines the five review questions and handoff limits.
