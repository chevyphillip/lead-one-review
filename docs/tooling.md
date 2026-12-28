# Tooling

Select tools for the confirmed feature and approved inputs. The lead owns the shared record. Each reviewer needs a fresh context and a view limited to its assigned evidence.

Before any native command, enumerate available MCP tools and skills from your harness catalogs. Page through list APIs when available; on search-only catalogs, report visible tools and the limit. Read the schemas of tools needed for this role. Record the inventory reference, relevant capability names, and gaps. Keep catalogs, credentials, and endpoint configurations out of reviewer packets. Packet-only reviewers with no native commands skip catalog discovery.

| Task | Tool or artifact | How to use it |
|---|---|---|
| Confirm the scope | The harness question tool, such as `request_user_input_async` or `AskUserQuestion` | Ask one focused question. Use Grill Me when selected and available, or use chat in a text-only harness. |
| Read evidence | Local file reader, `rg`, or a local parser for approved exports | Cite the path and lines at the pinned commit, or the record ID and export revision. |
| Check execution context | Runtime metadata or the [system check](system-constraints.md#system-check) | Record the actual OS, hostname, effective user, and local time with its UTC offset. |
| Assign and watch reviews | Codex, Claude Code, or any harness with subagent or delegation controls | Pin each tier and effort. Register each session with [role tiers and watcher](orchestration.md). Use waves for the five pairs. |
| Draw the map | Mermaid | Label each connection with an evidence ID. Keep the editable diagram in the run record. |
| Show the map | `html_preview` and `html_render`, when available | Pass an HTML rendering to the preview tool, then display it in the thread. |
| Check a claim | A local comparison against an approved contract, fixture, or saved result | Record the method, locator, and what that source can establish. |
| Record the result | A project copy of the [shared context template](../shared-context.md) | The lead updates the map, evidence rows, handoff count, and open decisions. |

Choose an isolation mode and record it in shared context. Use `enforced` (separate sandbox or container), `packet` (inline excerpts without shell tools), or `policy-only` (shared workspace). Keep the lead's draft map and peer conclusions outside each reviewer's view until blind submissions close. Use evidence IDs and field names when a record contains private data.
