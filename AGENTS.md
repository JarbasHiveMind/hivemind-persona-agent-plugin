# AGENTS.md: hivemind-persona-agent-plugin

An agent protocol of hivemind-core that answers with an ovos-persona, with no OVOS skills.

## Map

- `hivemind_persona_agent_plugin/__init__.py`: `PersonaAgentProtocol` (utterances, `QUERY`, delivery to peers).
- `tests/`: unit tests; `tests/e2e/` runs a server in process.
- `docs/`: start at `docs/index.md`.

## Set up and test

Use your own venv in the clone, never a shared one.

```bash
uv venv && uv pip install --python .venv/bin/python --prerelease=allow -e ".[test]"
.venv/bin/pytest tests/
```

## Rules

- `natural_language_query` is a generator and ends with `None`, also when the persona raises. A `None` as the first item declines the query.
- Utterances of one session are answered in order, and a waiting utterance holds no worker.
- A message whose `source` is a connected peer is a request. Never send it back.
- Keep both forms of the `persona` setting: a path and an object.
- Tests load the persona of the README quickstart. Keep its name `MyAssistant`. Its engine must come from a direct dependency of the plugin.
- Do not add access control here. It belongs to hivemind-core and its policy plugins.

## Contributions

- Open a draft pull request against `dev`. Use conventional commits, with `feat:` only for a capability that a user can see.
- Dependencies are floor pins in `pyproject.toml`, with no lock file and no install from git.
- Do not edit `version.py` or `CHANGELOG.md`.
- A regression test fails without the fix and passes with it.
- An agent opens every pull request and issue with a line that names its model and says that no person reviewed the text.
