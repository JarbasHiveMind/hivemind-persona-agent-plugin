# Development
<!-- agent-hint
covers: how to test the plugin and how releases are made
source: pyproject.toml, .github/workflows/
generated: no
verify: python3 -c 'import re,json,pathlib;t=pathlib.Path("docs/development.md").read_text();[json.loads(b) for b in re.findall(r"^```json\n(.*?)^```",t,re.S|re.M)];[compile(b,"x","exec") for b in re.findall(r"^```python\n(.*?)^```",t,re.S|re.M)]' && grep -q 'hivescope' pyproject.toml && grep -q 'pytest tests/' docs/development.md
see: index.md
-->

This page is for a change to the plugin itself.

## Tests

```bash
git clone https://github.com/JarbasHiveMind/hivemind-persona-agent-plugin
cd hivemind-persona-agent-plugin
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e ".[test]"
.venv/bin/pytest tests/
```

`tests/e2e/` runs a server in process with `hivescope`, which the `test` extra installs.

Some tests load the persona of the [README](../README.md#quickstart). Keep its name `MyAssistant` and its engine `ovos-chat-openai-plugin`.

## Branches and releases

Open a pull request against `dev`. A merge to `dev` publishes an alpha to PyPI and proposes the stable release. A merge that changes only documentation does neither. A push to `master` publishes a stable release. The workflows write `version.py`.

---
[← Access](access.md) · [Home](index.md)
