# Tooling

Select tools for the confirmed feature and approved inputs. The lead owns the shared record. Each reviewer needs a fresh context and a view limited to its assigned evidence.

| Task | Tool or artifact | How to use it |
|---|---|---|
| Confirm the scope | The harness question tool, such as `request_user_input_async` or `AskUserQuestion` | Ask one focused question. Use Grill Me when selected and available, or use chat in a text-only harness. |
| Read evidence | Local file reader, `rg`, or a local parser for approved exports | Cite the path and lines at the pinned commit, or the record ID and export revision. |
| Assign reviews | T3 delegation or native subagents | Use ten distinct reviewer sessions in five pairs. Use waves when concurrent slots are limited. |
| Draw the map | Mermaid | Label each connection with an evidence ID. Keep the editable diagram in the run record. |
| Show the map in T3 | `html_preview` and `html_render`, when available | Pass an HTML rendering to the preview tool, then display it in the thread. |
| Check a claim | A local comparison against an approved contract, fixture, or saved result | Record the method, locator, and what that source can establish. |
| Record the result | A project copy of the [shared context template](../shared-context.md) | The lead updates the map, evidence rows, handoff count, and open decisions. |

Give reviewers isolated read-only inputs or text-only evidence packets. Keep the lead's draft map and peer conclusions outside each packet. Use evidence IDs and field names when a record contains private data.
