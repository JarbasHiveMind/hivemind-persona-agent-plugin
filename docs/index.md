# hivemind-persona-agent-plugin documentation
<!-- agent-hint
covers: the reading order of the docs and one line for each page
source: docs/
generated: no
verify: diff <(ls docs/*.md | grep -v index.md | xargs -n1 basename | sort) <(grep -o '([a-z0-9-]*\.md)' docs/index.md | tr -d '()' | sort -u)
see: ../README.md
-->

The plugin makes hivemind-core answer its clients with a persona.

```mermaid
flowchart LR
    C[client] -->|utterance| H[hivemind-core]
    H --> P[this plugin]
    P --> L[persona]
    L -->|sentences| P
    P -->|speak| C
```

## Quickstart

Make a venv, a persona file and the `agent_protocol` block as the [README](../README.md#quickstart) shows. Then install and start the server:

```bash
uv pip install --prerelease=allow hivemind-core hivemind-persona-agent-plugin
hivemind-core listen
```

The server log holds the message `Agent protocol: PersonaAgentProtocol` when the plugin loads. It holds `hivemind-core service ready!` when the server is ready.

A client must have an identity and a permission to send utterances. The [README](../README.md#quickstart) shows both steps and a script that asks a question.

## Pages

| Page | What you get there |
| :--- | :--- |
| [Configuration](configuration.md) | the persona file, its settings and the conversation history |
| [Message flow](message-flow.md) | how utterances and `QUERY` messages are answered, and what a failure sounds like |
| [Access](access.md) | what a client may send |
| [Development](development.md) | tests and releases |
