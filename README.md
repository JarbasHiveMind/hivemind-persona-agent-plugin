# hivemind-persona-agent-plugin
<!-- agent-hint
covers: what the plugin does, how to install it and one full round trip
source: hivemind_persona_agent_plugin/__init__.py, pyproject.toml
generated: no
verify: python3 -c 'import re,json,pathlib;t=pathlib.Path("README.md").read_text();[json.loads(b) for b in re.findall(r"^```json\n(.*?)^```",t,re.S|re.M)];[compile(b,"x","exec") for b in re.findall(r"^```python\n(.*?)^```",t,re.S|re.M)]' && grep -q 'hivemind.agent.protocol' pyproject.toml
see: docs/index.md
-->

`hivemind-persona-agent-plugin` plugs into [hivemind-core](https://github.com/JarbasHiveMind/HiveMind-core) and answers for it: the answers come from an [ovos-persona](https://github.com/OpenVoiceOS/ovos-persona), a language model or another chat plugin, with no OVOS skills and no message bus service.

## Install

```bash
uv pip install --prerelease=allow hivemind-core hivemind-persona-agent-plugin
```

The plugin needs Python 3.10 or later. Without `--prerelease=allow` you get hivemind-core 4.0.0 and version 0.0.1 of the plugin, which these pages do not describe.

## Quickstart

This quickstart needs an OpenAI-compatible chat endpoint. Save the persona as `~/.config/ovos_persona/persona.json`, with the address and model of your endpoint:

```json
{
  "name": "Kitchen Assistant",
  "solvers": ["ovos-chat-openai-plugin"],
  "ovos-chat-openai-plugin": {
    "api_url": "http://localhost:8000/v1",
    "model": "local-model",
    "key": "none"
  }
}
```

Select the plugin in `~/.config/hivemind-core/server.json`:

```json
{
  "agent_protocol": {
    "module": "hivemind-persona-agent-plugin",
    "hivemind-persona-agent-plugin": {
      "persona": "~/.config/ovos_persona/persona.json"
    }
  }
}
```

Add a client, save its identity, and start the node. `add-client` prints the access key and the password.

```bash
hivemind-core add-client --name kitchen \
    --allow recognizer_loop:utterance --allow ovos.utterance.handle
hivemind-client --app demo set-identity --key <access key> --password <password> \
    --host ws://127.0.0.1 --port 5678
hivemind-core listen
```

Save this as `ask.py`:

```python
import sys
import threading

from hivemind_bus_client.client import HiveMessageBusClient
from hivemind_bus_client.identity import NodeIdentity
from ovos_bus_client.message import Message

client = HiveMessageBusClient(identity=NodeIdentity(app_name="demo", shared_fallback=False))
done = threading.Event()
client.on_mycroft("speak", lambda m: print("speak:", m.data["utterance"]))
client.on_mycroft("ovos.utterance.handled", lambda m: done.set())
client.on_mycroft("hive.policy.denied", lambda m: (print("denied:", m.data["code"]), done.set()))
client.connect()
client.wait_for_handshake()
for text in sys.argv[1:]:
    done.clear()
    client.emit_mycroft(Message("recognizer_loop:utterance",
                                {"utterances": [text], "lang": "en-US"}))
    done.wait(30)
client.close()
```

The output below is from a run against a stand-in endpoint that repeats the question and counts the questions of the conversation.

```console
$ python ask.py "what is a mesh" "and a satellite"
speak: You asked: what is a mesh.
speak: This is question 1 of the conversation.
speak: You asked: and a satellite.
speak: This is question 2 of the conversation.
```

The script has its own identity, under `~/.config/hivemind/demo/`. The client also writes log lines, which are not shown.

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Index](docs/index.md) | a short start and the reading order |
| [Configuration](docs/configuration.md) | the persona file, its settings and the conversation history |
| [Message flow](docs/message-flow.md) | how utterances and `QUERY` messages are answered, and what a failure sounds like |
| [Access](docs/access.md) | what a client may send |
| [Development](docs/development.md) | tests and releases |

## License

Apache 2.0.

## Credits

Developed by [TigreGótico](https://tigregotico.pt) for
[OpenVoiceOS](https://openvoiceos.org).

[![NGI0 Commons Fund](./ngi.png)](https://nlnet.nl/project/OpenVoiceOS)

This project was funded through the [NGI0 Commons Fund](https://nlnet.nl/commonsfund),
a fund established by [NLnet](https://nlnet.nl) with financial support from the
European Commission's [Next Generation Internet](https://ngi.eu) programme, under
the aegis of [DG Communications Networks, Content and Technology](https://commission.europa.eu/about-european-commission/departments-and-executive-agencies/communications-networks-content-and-technology_en)
under grant agreement No [101135429](https://cordis.europa.eu/project/id/101135429).
