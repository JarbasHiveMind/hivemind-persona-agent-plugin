# hivemind-persona-agent-plugin documentation
<!-- agent-hint
covers: the reading order of the docs and one line for each page
source: docs/
generated: no
verify: diff <(ls docs/*.md | grep -v index.md | xargs -n1 basename | sort) <(grep -o '([a-z0-9-]*\.md)' docs/index.md | tr -d '()' | sort -u)
see: ../README.md
-->

The plugin makes hivemind-core answer its clients with a persona.

## Quickstart

With a persona file and the `agent_protocol` block of the [README](../README.md#quickstart):

```bash
uv pip install --prerelease=allow hivemind-core hivemind-persona-agent-plugin
hivemind-core listen
```

The log names the plugin:

```text
Agent protocol: PersonaAgentProtocol
hivemind-core service ready!
```

## Pages

| Page | What you get there |
| :--- | :--- |
| [Configuration](configuration.md) | the persona file, its settings and the conversation history |
| [Message flow](message-flow.md) | how utterances and `QUERY` messages are answered, and what a failure sounds like |
| [Access](access.md) | what a client may send |
| [Development](development.md) | tests and releases |
