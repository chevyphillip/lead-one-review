# Lead One review

Map one feature from approved source or redacted evidence. A lead coordinates five blind reviewer pairs and a watcher.

## Use the skill

In a new Codex session, try `$lead-one-review preflight only`. In Claude Code, use `/lead-one-review preflight only`. The lead reports the OS, host, effective user, and local time with its UTC offset.

For an engagement, say **“Use Lead One to map first-time account creation from the signup form through the account-created confirmation. Ask one scope question at a time.”**

The [lead prompt](lead-one.md) also works as a direct entry point. A full run needs explicit role tiers, supervision settings, and an approved record location. The [system constraints](docs/system-constraints.md) and [role tiers and watcher](docs/orchestration.md) describe those steps.

## Prerequisites

1. Install Python 3.11 or later. The bundled scripts use the standard library only.
2. Use a POSIX `sh` shell for the host preflight.

## Install

Keep the whole repository together. The [skill entry](SKILL.md) uses relative paths.

1. Create the personal skill directory.

```sh
mkdir -p "$HOME/.agents/skills"
```

2. Clone this public repository into that directory.

```sh
git clone https://github.com/chevyphillip/lead-one-review.git "$HOME/.agents/skills/lead-one-review"
```

3. For Claude Code, link that same installation into its personal skill directory.

```sh
mkdir -p "$HOME/.claude/skills"
ln -s "$HOME/.agents/skills/lead-one-review" "$HOME/.claude/skills/lead-one-review"
```

4. For another Agent Skills harness, register the same folder in its user skill catalog.
5. Open a new session and verify that the catalog lists `lead-one-review`.

Codex, Claude Code, or any agent harness that supports subagents or delegation can run the workflow. [Codex skill locations](https://learn.chatgpt.com/docs/build-skills) · [Claude Code skill locations](https://code.claude.com/docs/en/skills)

## Running tests

1. Change to the repository root.
2. Run the unit tests.

```sh
python3 -m unittest discover -s tests
```

3. Run the host preflight check.

```sh
sh scripts/preflight.sh
```

## Architecture overview

The lead confirms one feature scope with the owner. The lead then publishes a draft feature map from approved source or redacted evidence.

Ten independent reviewers work in five pairs. Each pair answers one neutral question. Reviewers cannot see peer handoffs, earlier verdicts, or the draft map until all ten blind submissions close.

The watcher ledger records session lifecycle events for the lead, optional watcher, and reviewers. It can authorize one continuation after a confirmed transport timeout at a safe read checkpoint. The lead reconciles claims and writes the shared record.

Role tiers stay model-agnostic: `lead`, `standard`, and `deep`. The harness catalog supplies the concrete model and effort at run time.

## Limitations

This skill maps approved source or redacted evidence. It does not run live exploitation.

A claim about runtime behavior stays open when the evidence covers only a design or fixture.

A run with fewer than ten distinct reviewer handoffs is incomplete.

The bundled preflight needs a POSIX host. Another platform needs an equivalent host check.

## License

This project uses the MIT License. See [LICENSE](LICENSE).

Report security issues through [SECURITY.md](SECURITY.md). See [CONTRIBUTING.md](CONTRIBUTING.md) for tests and pull requests.
