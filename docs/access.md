# Access
<!-- agent-hint
covers: what a client may send to a node with a persona
source: hivemind_persona_agent_plugin/__init__.py
generated: no
verify: python3 -c 'import re,json,pathlib;t=pathlib.Path("docs/access.md").read_text();[json.loads(b) for b in re.findall(r"^```json\n(.*?)^```",t,re.S|re.M)];[compile(b,"x","exec") for b in re.findall(r"^```python\n(.*?)^```",t,re.S|re.M)]' && grep -q 'recognizer_loop:utterance' hivemind_persona_agent_plugin/__init__.py
see: development.md
-->

This page sets what a client may ask.

A client sends only the message types that its credential allows. A voice satellite can send `ovos.utterance.handle`, and `hivemind-client terminal` sends `recognizer_loop:utterance`. Allow both:

```bash
hivemind-core add-client --name kitchen \
    --allow recognizer_loop:utterance --allow ovos.utterance.handle
```

A client with no permission for the type it sends receives `hive.policy.denied` with the code `acl_disallowed_type`.

The plugin answers utterances only. It reads the session id and the language of a message. The skill and intent block lists of a client have no effect, because a persona runs no OVOS skills.

---
[← Message flow](message-flow.md) · [Home](index.md) · [Development →](development.md)
