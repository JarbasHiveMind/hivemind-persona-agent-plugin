"""The persona in the README quickstart works with the declared dependencies."""
import json
import re
from importlib.metadata import entry_points, requires
from pathlib import Path

from ovos_persona import Persona

README = Path(__file__).parent.parent / "README.md"


def quickstart_persona() -> dict:
    blocks = re.findall(r"```json\n(.*?)```", README.read_text(), re.DOTALL)
    return next(p for p in map(json.loads, blocks) if "solvers" in p)


def test_quickstart_engine_is_a_direct_dependency():
    engine = quickstart_persona()["solvers"][0]
    providers = {ep.dist.name.replace("_", "-") for ep in entry_points() if ep.name == engine}
    declared = {re.match(r"[\w.-]+", r)[0]
                for r in requires("hivemind-persona-agent-plugin")
                if "extra ==" not in r}
    assert providers == {"ovos-openai-plugin"}
    assert providers <= declared


def test_quickstart_persona_loads():
    config = quickstart_persona()
    persona = Persona(name=config["name"], config=config)
    assert list(persona.solvers.loaded_modules) == ["ovos-chat-openai-plugin"]
