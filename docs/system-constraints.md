# System constraints

## System check

1. Inventory the session's MCP tools and skills through its catalogs before any native command.
2. Follow all pages and include deferred entries. Report each catalog's source, count, one available name, and any gaps.
3. Prefer trusted runtime metadata that identifies the actual execution host, effective user, and current local time with its UTC offset.
4. On a POSIX host, run the bundled [preflight script](../scripts/preflight.sh) once if metadata lacks a field.
5. Report the OS and hostname, effective user, and local timestamp together. Return these fields immediately for a preflight-only request.

Run `sh scripts/preflight.sh` from the installed skill directory. A different platform can use a brokered equivalent. Each field must come from the same execution context. A shell failure or a missing field leaves the check incomplete. Record the available facts and the gap.

In Codex code mode, combine directly exposed MCP tools with the `mcp__` names from `ALL_TOOLS`. Count each identifier once. Use the injected skills list. A standard MCP client can enumerate `tools/list` on each connected server. Use its harness catalog for skills. An empty complete catalog has count zero. An unavailable catalog has an unknown count.

Use the local result only for that host. Repeat the check once on each additional execution host before assigning work there. A coordinator's clock, login name, or host label does not identify a remote worker.

Every new agent inspects its own catalogs before a native command. A text-only reviewer uses the injected tool and skill lists. If a catalog is incomplete, report the gap and hold native commands until discovery finishes. Use available catalog and runtime metadata tools in the meantime. Discovery grants no permission to call a tool.

## Host profiles

| System | Operating constraint | Agent action |
|---|---|---|
| Chevy's managed Mac | The owner reports that CrowdStrike Falcon monitors resource use, tool launches, and shell commands, including Bash. It can block an action or generate an alert. | Prefer an approved MCP reader. Keep local checks small. On a block or related alert, stop the affected work and notify the lead. |
| Other execution hosts | The owner or an approved host profile supplies the controls, permitted tools, resource limits, and contact for a block. | Apply the profile for the reported host. Mark missing details as unknown and ask only when they affect the task. |

Record the host, task, local time, and an approved alert reference. Leave raw command content and endpoint telemetry in their approved stores. Keep Falcon and other endpoint controls active. A security block ends that attempt across shells, tools, hosts, and providers.
