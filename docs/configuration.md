# Configuration
<!-- agent-hint
covers: the persona setting, the persona file and the conversation history
source: hivemind_persona_agent_plugin/__init__.py:PersonaAgentProtocol.__post_init__
generated: no
verify: python3 -c 'import re,json,pathlib;t=pathlib.Path("docs/configuration.md").read_text();[json.loads(b) for b in re.findall(r"^```json\n(.*?)^```",t,re.S|re.M)];[compile(b,"x","exec") for b in re.findall(r"^```python\n(.*?)^```",t,re.S|re.M)]' && grep -q PersonaAgentProtocol hivemind_persona_agent_plugin/__init__.py
see: message-flow.md
-->

This page sets the persona that answers.

## Example

The plugin registers as `hivemind-persona-agent-plugin` in the `hivemind.agent.protocol` entry point group. The plugin has one setting, `persona`, under its own name in `server.json`. It is the path of a persona file, or the persona itself:

```json
{
  "agent_protocol": {
    "module": "hivemind-persona-agent-plugin",
    "hivemind-persona-agent-plugin": {
      "persona": {
        "name": "Kitchen Assistant",
        "solvers": [
          "ovos-chat-openai-plugin"
        ],
        "ovos-chat-openai-plugin": {
          "api_url": "http://localhost:8000/v1",
          "model": "local-model",
          "key": "none"
        }
      }
    }
  }
}
```

| Key | Default | Effect |
| :--- | :--- | :--- |
| `persona` | none, required | a path to a persona JSON file (`~` expands), or the persona as an object |

The plugin reads the file at start. Restart `hivemind-core` after a change. With no persona, `hivemind-core listen` stops with `ValueError: personas must have at least 1 utterance handler`.

## The persona file

| Field | Effect |
| :--- | :--- |
| `name` | name of the persona; `HiveMind Persona` when absent |
| `solvers` or `handlers` | plugin names, in the order to try them; at least one |
| `<plugin name>` | the settings of that plugin |
| `memory_module` | memory plugin; `ovos-agents-short-term-memory-plugin` when absent, `""` for no memory |

The first plugin that gives an answer ends the search. A name that is not installed stops the start.

`ovos-chat-openai-plugin` comes with `ovos-persona`. It reads `api_url` (default `https://api.openai.com/v1`), `key`, `model`, `system_prompt`, `max_tokens` (default 300) and `temperature` (default 0.5). Set `api_url` for a local server.

## Conversation history

The persona keeps a history for each session of a client, so a follow-up question sees the earlier turns. The default memory plugin keeps the last 5 messages of a session, in memory. A restart of `hivemind-core` clears it. To keep more, add its settings to the persona file:

```json
{
  "ovos-agents-short-term-memory-plugin": {"max_history": 20}
}
```

---
[← Index](index.md) · [Home](index.md) · [Message flow →](message-flow.md)
