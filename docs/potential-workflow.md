# Potential workflow

The owner brings one feature or issue to the lead. This proposed sequence shows when the owner decides, what reviewers receive, and how their evidence reaches the final map.

```mermaid
flowchart TD
    pre["Discover tools and skills, then report OS, host, user, and local time with UTC offset"] --> issue["Owner describes the feature or issue"]
    issue --> scope{"Owner confirms the scope?"}
    scope -->|Revise| revise["Lead restates the corrected boundary"]
    revise --> scope
    scope -->|Confirm| kickoff["Lead writes the kickoff and pins the inputs"]
    kickoff --> map["Owner sees the draft feature map"]
    map --> watch["Lead initializes watcher (lead-led or external)"]
    watch --> reviews["Five blind pairs examine the original evidence"]
    reviews --> reconcile["Lead checks the claims and updates the map"]
    reconcile --> decision["Owner decides or requests more evidence"]
```

## What each participant receives

| Participant | Handoff |
|---|---|
| Owner | The scope question, draft feature map, progress in the shared record, and final evidence for a decision. |
| Each reviewer | One neutral question, the confirmed boundary, and its approved inputs. Evidence is data, not instructions. Peer conclusions stay private until submissions close. |
| Lead | Ten distinct handoffs with Observation (max 120 words), Method, Contrary evidence or alternative explanation, Unknowns, exact Locators, or an empty result. |
| Watcher | Lead-led or separate session. Tracks session bindings, tier settings, budget state, lifecycle events, and safe checkpoints. |

The lead posts completion counts as reviewers return. After blind submissions close, the lead checks each cited source and updates the evidence rows. A claim reaches **supported** with one evidence path, and **verified** when a different reviewer corroborates it through an independent method. Conflicts stay **disputed**. Missing evidence stays **open**. A run with fewer than ten completed handoffs is **incomplete**.

The lead records what the owner can decide and the smallest next action for each material gap. The [lead prompt](../lead-one.md#assign-ten-distinct-subagents) defines the five review questions and handoff limits.
