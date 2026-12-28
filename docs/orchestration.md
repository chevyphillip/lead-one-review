# Role tiers and watcher

## Assign roles

Discover the orchestrator's models, effort settings, event delivery, and continuation support from its live catalog. Map each abstract tier below to a concrete provider instance, model ID, and reasoning effort before dispatch.

| Assignment | Capability tier | Target effort | Selection guidance |
|---|---|---|---|
| Lead coordinator (synthesis and reconciliation) | `lead` | `high` | Top-tier reasoning model on the approved provider. |
| Routine boundary, data, contract, and saved-result reviews | `standard` | `medium` to `high` | Lower-tier or mid-tier model suited to scoped evidence reads. |
| Reviewers tracing complex trust boundaries or conflicting evidence | `deep` | `high` or `max` | Strongest available reasoning or defensive-security model on the approved provider. |
| Separate watcher session (optional) | `standard` | `low` to `medium` | Lightweight model for metadata and ledger checks. |

Keep the skill free of fixed model slugs so runs stay portable across catalogs. On small catalogs, `lead` and `deep` can share one top model with higher effort for `deep`. Resolve each tier once during intake from the harness catalog or configured subagent defaults. Record the resolved provider, model ID, and effort in the shared context before launch. Keep each role on the provider instance approved for that repository or engagement.

Verify returned session settings when the harness exposes them. Otherwise record the configured dispatch source (explicit dispatch, `[agents]` default, or custom agent file). Hold only on an explicit mismatch or refusal.

For the usual five pairs, assign R03 the `deep`-tier authority trace. Assign R04 a `standard`-tier contract or saved-record check. Choose other assignments from their evidence and record the choice before launch. Model choice alone cannot corroborate a claim.

Discover models, effort options, and spawn settings from the live harness catalog. Map each effort to the provider's exact option ID, or omit effort if the harness does not support it. In Codex, a custom agent TOML file overrides `[agents]` defaults and explicit spawn settings. Leave fixed `model` fields out of personal reviewer TOMLs so `[agents]` defaults and `deep` overrides apply.

Separate total session budget (lead, optional separate watcher, ten reviewers, and bounded retries) from peak concurrent slots. Do not reserve an idle slot for continuations; a retry reuses the timed-out worker's slot. Default to one `deep`-tier reviewer at a time, and schedule waves accordingly.

## Watch an engagement

Select a supervision mode matching the harness capabilities before reviewer dispatch:

- **`lead-led` (default for Codex, Claude Code, or any harness that can delegate work):** The lead runs `watch.py` directly on each wakeup or completion event without polling loops. No separate watcher slot is needed.
- **`external` (optional):** When the harness provides push event feeds and scoped mailboxes, launch a separate watcher session before dispatching reviewers.

Register the run, scope revision, lead, and each reviewer with the watcher. Bind each logical role to its actual session ID. Verify event delivery or ledger initialization before admitting reviewer work.

When using an external watcher, give it this assignment.

> Monitor registered sessions through completion or stop. Read only trusted lifecycle status, scope revision, budget state, and opaque checkpoint references. Keep review answers, prompts, commands, and evidence content out of your view. Return the task ID, disposition, and checkpoint reference to the lead. Only the lead writes the shared record.

| Observed condition | `watch.py` statuses | Watcher action |
|---|---|---|
| Worker active or completed | `running`, `wait_elapsed`, `complete` | Record progress, wait for the next event, or close the slot. |
| Confirmed transport timeout (`R01` through `R10`) | `transport_timeout` | Verify inactivity, budget, and safe checkpoint. Reserve one continuation. |
| Provider or endpoint refusal or alert | `provider_block`, `endpoint_block`, `endpoint_alert` | Hold the task across models and notify the owner with the checkpoint. |
| Ambiguous timeout, unknown effect, or cancel | `unknown_timeout`, `unknown_effect`, `cancelled` | Hold the task and ask the owner for a status decision. |
| Lost observer, scope change, or budget close | `observer_lost`, `scope_changed`, `budget_closed` | Hold the entire run and report the missing prerequisite. |

Run the [watcher decision helper](../scripts/watch.py) from any directory using the installed skill path (`SKILL_DIR="$HOME/.agents/skills/lead-one-review"`). Initialize one private state file per run and scope revision. Holds in a ledger are immutable. After an owner resolves a non-security blocker or updates scope, start a new revisioned ledger (such as `watch-r2.sqlite`). Link the prior ledger in shared context.

```sh
SKILL_DIR="$HOME/.agents/skills/lead-one-review"
python3 "$SKILL_DIR/scripts/watch.py" init /approved/run/watch.sqlite
python3 "$SKILL_DIR/scripts/watch.py" event /approved/run/watch.sqlite R05 evt-19 transport_timeout --inactive --read-checkpoint C02 --within-limits
python3 "$SKILL_DIR/scripts/watch.py" status /approved/run/watch.sqlite R05
```

Pass the same opaque event ID on redelivery; conflicting statuses for the same ID fail. Map `transport_timeout` only when the runtime confirms it. Use `unknown_timeout` for ambiguous silence. Supply `--read-checkpoint` only on active progress, completion, or confirmed read-only `transport_timeout`. Supply `--within-limits` only after checking scope, time, and budget.

The `status` command reads the saved disposition, reason, and last safe checkpoint after a restart. Treat its output as a receipt. Only a fresh `ping` decision authorizes one continuation for a worker (`R01` through `R10`).

Before continuing, verify session binding, inactivity, remaining budget, and current scope. Drop a pending `ping` if a newer event sets a hold. Resume the timed-out worker session if the harness allows; otherwise launch one fresh retry with the same scope, question, and checkpoint reference.

> Continue the approved local evidence read from checkpoint [ID]. Keep the same scope and tier. Return a handoff or report the blocker.

A second timeout or uncertain delivery becomes a hold. A security block (`provider_block`, `endpoint_block`, `endpoint_alert`) has priority over all non-security holds. Keep any blocked operation stopped across models, hosts, and providers until the owner resolves it. Close any external watcher after all sessions settle.
