# Model assignments and watcher

## Assign roles

Discover the orchestrator's models, effort settings, event delivery, and continuation support. Set the provider instance, model ID, and effort on **each** dispatch. Verify the effective settings on the returned session. Keep personal engagement roles on the approved personal provider instance.

| Assignment | Model | Reasoning effort |
|---|---|---|
| Lead when launched as a child, Caido setup, and watcher | `gpt-5.6-sol` | `high` |
| Routine boundary, data, contract, and saved-result reviews | `gpt-5.6-sol` | `high` |
| Reviewers tracing complex trust boundaries or conflicting evidence | `gpt-daybreak-blue-latest` | `max` |

For the usual five pairs, assign R03 the complex authority trace. Assign R04 the independent contract or saved-record check. Choose other assignments from their evidence and record the choice before launch. Model choice alone cannot corroborate a claim.

In T3, discover the catalog with `orchestrator_capabilities`. Pass `target.providerInstanceId`, `target.model`, and `target.options.reasoningEffort` to each `delegate_task`. Other harnesses use their explicit equivalents. If a setting is unavailable or the returned assignment differs, hold that role and tell the owner.

Count the lead, watcher, setup agent, reviewers, and any continuation against the agreed limits. Reserve the watcher's slot throughout the run. Finish setup before starting reviewer waves. Default to one max-effort reviewer at a time. Start another only within the confirmed budget.

## Watch an engagement

Launch one separate watcher before the setup agent. Register the run and scope revision, lead, setup agent, and each reviewer with it. Bind each logical role to its actual session ID. Check event delivery with a setup status acknowledgment before admitting work.

Use the orchestrator's lifecycle events. If only the lead receives them, relay each status change to the watcher through its scoped mailbox. Follow the orchestrator's wait or next-action contract. Keep a watcher session available on events without running a polling loop. The coordinator observes the watcher itself. Loss of observation pauses dispatch.

If the harness lacks event delivery or a scoped mailbox, report the missing supervision capability before a full run. If it cannot resume the original session, send a hold to the lead.

Give the watcher this assignment.

> Monitor the registered sessions through completion or a stop. Read only trusted lifecycle status, scope revision, budget state, and opaque checkpoint references. Keep review answers, prompts, commands, and HTTP content out of your view. Return the task ID, disposition, and checkpoint reference to the lead. Only the lead writes the shared record.

| Observed condition | Watcher action |
|---|---|
| Running, complete, or delivery wait expired while the worker remains active | Record progress or wait for the next event. |
| Confirmed transport timeout | Verify inactivity, current scope and budget, and a saved read-only checkpoint. Reserve one continuation for the same session. |
| Provider refusal, content block, or Falcon block or alert | Hold the affected task and notify the owner with the reason category and last safe checkpoint. |
| Unknown timeout, missing status, missing checkpoint, or uncertain side effect | Hold the task and request a status decision. Reconcile an uncertain project creation through the setup procedure. |
| Lost capture, event feed, scope, or budget | Pause affected work. The lead reports the missing prerequisite. |

Use the [watcher decision helper](../scripts/watch.py) for each material event. Initialize one private state file per run and scope revision in the approved run folder. Reuse it on restart. A recorded hold persists. The helper returns a decision. The orchestrator delivers any permitted message.

```sh
python3 scripts/watch.py init /approved/run/watch.sqlite
python3 scripts/watch.py event /approved/run/watch.sqlite R05 evt-19 transport_timeout --inactive --read-checkpoint C02 --within-limits
python3 scripts/watch.py status /approved/run/watch.sqlite R05
```

Pass the same opaque event ID on redelivery. Map a reason to `transport_timeout` only when the runtime confirms it. Use `unknown_timeout` for ambiguous silence. Supply `--read-checkpoint` only for a confirmed local read with no pending side effect. Supply `--within-limits` only after checking scope, time, and remaining budget.

The `status` command reads the saved disposition, reason category, and last known safe checkpoint after a restart. Treat its output as a receipt. Only a fresh `ping` decision can authorize delivery.

Before delivery, verify the session binding, inactivity, remaining budget, and current scope. The ledger must still show the same `ping`, `transport_timeout`, and checkpoint. Drop a pending ping if a newer event takes precedence. Send once to that same worker using the reserved checkpoint.

> Continue the approved local evidence read from checkpoint [ID]. Keep the same scope and model. Return a handoff or report the blocker.

An uncertain delivery or second timeout goes to the lead. A provider or endpoint block has priority over any pending ping. Keep the blocked operation stopped across models and providers. The owner can resolve the blocker or define a separately permitted task. Close the watcher after all registered sessions settle.
