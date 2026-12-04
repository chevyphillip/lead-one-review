# Lead One review

Map one feature from approved source or redacted evidence. A lead coordinates five blind reviewer pairs, a Caido setup agent, and a watcher.

## Use the skill

In a new Codex session, try `$lead-one-review preflight only`. In Claude Code, use `/lead-one-review preflight only`. The lead reports the OS, host, effective user, and current local time.

In OMP, use `/skill:lead-one-review preflight only` when its skill commands are enabled. [OMP skill commands](https://github.com/can1357/oh-my-pi/blob/main/docs/skills.md)

For an engagement, say **“Use Lead One to map first-time account creation from the signup form through the account-created confirmation. Ask one scope question at a time.”**

The [lead prompt](lead-one.md) also works as a direct entry point. A full run needs explicit model settings, lifecycle events, a dedicated Caido project, and an approved record location. The [system constraints](docs/system-constraints.md), [Caido check](docs/caido-precheck.md), and [watcher instructions](docs/orchestration.md) describe those steps.

## Install on another machine

Keep the whole repository together. The [skill entry](SKILL.md) uses relative paths. From a shell with access to the private repository, install into a new personal skill directory.

```sh
mkdir -p "$HOME/.agents/skills"
git clone https://github.com/chevyphillip/lead-one-review.git "$HOME/.agents/skills/lead-one-review"
```

For Claude Code, link that same installation into its personal skill directory.

```sh
mkdir -p "$HOME/.claude/skills"
ln -s "$HOME/.agents/skills/lead-one-review" "$HOME/.claude/skills/lead-one-review"
```

For another Agent Skills harness, register the same folder in its user skill catalog. Open a new session and verify that the catalog lists `lead-one-review`. T3 can coordinate sessions from a harness that exposes the required tools. [Codex skill locations](https://learn.chatgpt.com/docs/build-skills) · [Claude Code skill locations](https://code.claude.com/docs/en/skills)
