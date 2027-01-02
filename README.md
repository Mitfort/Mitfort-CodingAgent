# Mitfort

Mitfort is a command-line coding agent in early development.

## Getting started

Mitfort requires Python 3.14 or newer. Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then run these commands from the project root to set up the environment and explore the CLI.

```sh
uv sync
uv run mitfort --help
uv run mitfort --version
```

## Development

The CLI lives in [src/mitfort/cli.py](src/mitfort/cli.py). Run the [CLI tests](tests/test_cli.py) with pytest.

```sh
uv run pytest -q
```
