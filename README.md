[![Fjell Logging · Python. Trace application operations.](https://raw.githubusercontent.com/fjellgrunn/.github/852d51c72c2be6148576036a765d66b113c54f45/art/python-logging.jpg)](https://getfjell.com/logging.html?language=python)

[Field guide](https://getfjell.com/logging.html?language=python) · [Diagram](https://getfjell.com/diagrams.html?language=python#flow-logging) · [Connections](https://getfjell.com/architecture.html?language=python#part-logging) · [Playbook](https://github.com/fjellgrunn/python-logging/blob/e883770bd29160a8bf5370c15a8b6988415ddb27/docs/playbooks.md) · [For agents](https://getfjell.com/agents.html)

# Fjell logging for Python

> Trace an operation using its name and outcome. Exercise failure with synthetic records and check that private fields stay out of the output.

**Source preview · Python 3.11+ · Apache-2.0**

Small, typed operation events for Fjell readers and stores.

Emit just an operation and outcome. The vocabulary is closed so that a key, path,
payload, token or backend exception cannot become a log field. The application chooses
the sink and log level. This component never installs a global logger.

## Try this checkout

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[dev]'
python -m pytest
```

```python
from fjell_logging import Operation, Outcome, emit

emit(Operation.CREATE, Outcome.DUPLICATE)
```

## Component boundary

- Python distribution `fjell-logging` exposes `fjell_logging`. See the [implementation](src/fjell_logging/__init__.py) and [contract tests](tests).
- Related Fjell dependencies in this language — No Fjell prerequisites.
- The [component guide](https://getfjell.com/logging.html) compares roles across languages. The [Python integration repository](https://github.com/fjellgrunn/python) assembles the components.
- Use the checkout with Git available. Source dependencies, when present, use reviewed Git revisions. This preview has no package-registry release.

[Agent instructions](AGENTS.md) · [Playbooks](docs/playbooks.md) · [Implementation status](https://getfjell.com/languages.html#row-logging)
