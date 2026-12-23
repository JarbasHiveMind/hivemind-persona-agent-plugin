# Access
<!-- agent-hint
covers: what a client may send to a node with a persona
source: hivemind_persona_agent_plugin/__init__.py
generated: no
verify: python3 -c 'import re,json,pathlib;t=pathlib.Path("docs/access.md").read_text();[json.loads(b) for b in re.findall(r"^```json\n(.*?)^```",t,re.S|re.M)];[compile(b,"x","exec") for b in re.findall(r"^```python\n(.*?)^```",t,re.S|re.M)]' && grep -q 'recognizer_loop:utterance' hivemind_persona_agent_plugin/__init__.py
see: development.md
-->

This page sets what a client may ask.

The server accepts only the message types that you allow for a client. A client from `add-client` without `--allow` has none. A voice satellite can send `ovos.utterance.handle`, and `hivemind-client terminal` sends `recognizer_loop:utterance`. Allow both:

```bash
hivemind-core add-client --name kitchen \
    --allow recognizer_loop:utterance --allow ovos.utterance.handle
```

To allow the types for a client that exists, use its Node ID:

```bash
hivemind-core allow-msg recognizer_loop:utterance ovos.utterance.handle <node id>
```

A client with no permission for the type it sends receives `hive.policy.denied` with the code `acl_disallowed_type`.

## QUERY and CASCADE

A `QUERY` or a `CASCADE` carries an utterance, so its type must be in the allowed types too. It also needs a permission of its own:

| Message | Permission | Command that removes it |
| :--- | :--- | :--- |
| `QUERY` | escalate | `hivemind-core blacklist-escalate <node id>` |
| `CASCADE` | propagate | `hivemind-core blacklist-propagate <node id>` |

`add-client` gives a client both permissions. The server closes the connection of a client that sends one of these messages without the permission.

## What the plugin reads

The plugin answers utterances only. It reads the session id and the language of a message. The skill and intent block lists of a client have no effect, because a persona runs no OVOS skills.

---
[← Message flow](message-flow.md) · [Home](index.md) · [Development →](development.md)
