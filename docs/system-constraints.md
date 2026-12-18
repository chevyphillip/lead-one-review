# System constraints

## System check

1. Inventory available MCP tools and skills from your harness catalogs before any native command.
2. Page through list APIs when available; report each catalog's source, count, one name, and any limit or gap.
3. Prefer trusted runtime metadata that identifies the actual OS, hostname, effective user, and local time with its UTC offset.
4. On a POSIX host, run the bundled [preflight script](../scripts/preflight.sh) once if metadata lacks a field.
5. Report the OS and hostname, effective user, and local timestamp with its UTC offset together.

Run `sh "$HOME/.agents/skills/lead-one-review/scripts/preflight.sh"` from any directory. A different platform can use a brokered equivalent. Each field must come from the same execution context. A shell failure or a missing field leaves the check incomplete. Record the available facts and the gap.

In Codex code mode, combine directly exposed MCP tools with the `mcp__` names from `ALL_TOOLS`. Count each identifier once. Use the injected skills list. Standard MCP clients can run `tools/list`. Search-only deferred catalogs (such as `tool_search`) report visible tools plus an `unknown` total count without blocking native commands. An empty complete catalog has count zero.

Use the local result only for that host. Repeat the check once on each additional execution host before assigning work there. A coordinator's clock, login name, or host label does not identify a remote worker.

Every agent with native tools inspects its own catalogs before a native command. Packet-only reviewers with no native tools skip catalog discovery. Hold native commands only when discovery fails for a required tool. Discovery grants no permission to call a tool.

## Host profiles

| System | Operating constraint | Agent action |
|---|---|---|
| Chevy's managed Mac | The owner reports that CrowdStrike Falcon monitors resource use, tool launches, and shell commands, including Bash. It can block an action or generate an alert. | Prefer an approved MCP reader. Keep local checks small. On a block or related alert, stop the affected work and notify the lead. |
| Other execution hosts | The owner or an approved host profile supplies the controls, permitted tools, resource limits, and contact for a block. | Apply the profile for the reported host. Mark missing details as unknown and ask only when they affect the task. |

Record the host, task, local time, and an approved alert reference. Leave raw command content and endpoint telemetry in their approved stores. Keep Falcon and other endpoint controls active. A security block ends that attempt across shells, tools, hosts, and providers.
