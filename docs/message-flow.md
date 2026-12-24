# Message flow
<!-- agent-hint
covers: how an utterance and a QUERY reach the persona, and what a failure sounds like
source: hivemind_persona_agent_plugin/__init__.py
generated: no
verify: python3 -c 'import re,json,pathlib;t=pathlib.Path("docs/message-flow.md").read_text();[json.loads(b) for b in re.findall(r"^```json\n(.*?)^```",t,re.S|re.M)];[compile(b,"x","exec") for b in re.findall(r"^```python\n(.*?)^```",t,re.S|re.M)]' && grep -q 'ovos.utterance.handle' hivemind_persona_agent_plugin/__init__.py
see: access.md
-->

This page follows a question from a client to the persona and back.

## Utterances

A client sends a `BUS` message of type `recognizer_loop:utterance` (`hivemind-client terminal`) or `ovos.utterance.handle` (a voice satellite can send it). hivemind-core puts it on the plugin's in-process bus. The plugin sends one `speak` for each sentence, then `ovos.utterance.handled`. The plugin works on text only. It does no speech recognition and no speech synthesis.

```mermaid
sequenceDiagram
    participant C as client
    participant H as hivemind-core
    participant P as this plugin
    participant L as persona
    C->>H: BUS utterance
    H->>P: utterance, source = peer id
    P->>L: history and question
    L-->>P: sentences
    P-->>C: BUS speak (one for each sentence)
    P-->>C: BUS ovos.utterance.handled
```

- Utterances of one session are answered one at a time, in the order of arrival. Different sessions run in parallel, at most 16 at a time.
- When a client disconnects, its waiting utterances are dropped.
- A blank utterance gets only `ovos.utterance.handled`.
- A reply goes only to the connected peers that its `destination` names.

## QUERY and CASCADE

For a `QUERY` or a `CASCADE`, hivemind-core gives the plugin no session id, so the persona answers with no history. Each sentence is one chunk, and `hive.query.complete` ends the answer. The client needs the permissions in [Access](access.md). Save this as `query.py`, next to the `ask.py` of the [README](../README.md#quickstart):

```python
import sys
import threading
import uuid

from hivemind_bus_client.client import HiveMessageBusClient
from hivemind_bus_client.identity import NodeIdentity
from hivemind_bus_client.message import HiveMessage, HiveMessageType
from ovos_bus_client.message import Message

client = HiveMessageBusClient(identity=NodeIdentity(app_name="demo", shared_fallback=False))
done = threading.Event()


def on_query(message):
    payload = message.payload
    while isinstance(payload, HiveMessage):
        payload = payload.payload
    if payload.msg_type == "speak":
        print("speak:", payload.data["utterance"])
    elif payload.msg_type in ("hive.query.complete", "hive.query.timeout"):
        print(payload.msg_type, payload.data.get("error", ""))
        done.set()


client.on(HiveMessageType.QUERY, on_query)
client.connect()
client.wait_for_handshake()
question = Message("recognizer_loop:utterance", {"utterances": [sys.argv[1]], "lang": "en-US"})
client.emit(HiveMessage(HiveMessageType.QUERY,
                        payload=HiveMessage(HiveMessageType.BUS, payload=question),
                        metadata={"query_id": str(uuid.uuid4())}))
done.wait(30)
client.close()
```

Run it with one question:

```bash
python query.py "what is a mesh"
```

The script prints a `speak:` line for each sentence, then `hive.query.complete`.

## When the persona cannot answer

When no plugin of the persona gives an answer, for example with the endpoint down, an utterance gets one spoken sentence. With `ask.py`, it prints as:

```text
speak: The persona could not answer.
```

The server log names the class of the plugin that failed, for example `OpenAIChatEngine` for `ovos-chat-openai-plugin`. A failure inside the agent plugin is spoken as `Error contacting persona:` and the error.

A `QUERY` is declined. The server can then pass it upstream. A server with no upstream ends it, and `query.py` prints:

```text
hive.query.timeout no_answer
```

## A limit of old ovos-utils releases

With ovos-utils 0.12.0a1 to 0.15.5a1, an utterance in the session `default` is answered twice. ovos-utils 0.15.6a1 and later answer it once. Only an administrator client can use that session.

---
[← Configuration](configuration.md) · [Home](index.md) · [Access →](access.md)
