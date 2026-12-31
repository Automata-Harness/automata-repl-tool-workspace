# automata-repl-tool-workspace

Python REPL-Tool providing the `automata.workspace` namespace for workspace marker, vault layout and project registry inspection and management.

## Status

Pre-1.0, source-only. The tool is distributed as source, not published to PyPI. `dev` is the default integration branch and `main` is release-only. Feature and fix PRs target `dev` and are squash-merged; release PRs target `main` from `dev` with a merge commit. GitHub Actions workflows are currently disabled; run the local gates.

## Build and test

Prerequisites: Python 3.14. There is no build step; run the tests directly:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -p 'test_*.py'
```

The local gate checks formatting and lint with the pinned `ruff` and `ty` versions in `requirements-dev.txt`, then runs the unittest suite:

```sh
bash scripts/ci/gates.sh
```

## Package layout

| File                   | Contents                                                                                                    |
| ---------------------- | ----------------------------------------------------------------------------------------------------------- |
| `tool.toml`            | Manifest for package `workspace`, namespace `automata.workspace`, tool declarations, prompt and permissions |
| `workspace_tool.py`    | Workspace registry validation, vault initialization and project add/update/remove operations                |
| `tests/`               | Manifest contract tests and idempotent workspace initialization tests                                       |
| `requirements-dev.txt` | Pinned `ruff` and `ty` versions used by the gate                                                            |

The registry is `.automata/projects.toml` plus optional fragments under `.automata/projects/*.toml`; the vault layout is `.automata/vault/{public,internal,_meta}`. Mutations validate the complete prospective registry before an atomic write and never touch project source files. Permissions are `read:.` and `write:.automata`, with `network = false` and `subprocess = false`. The namespace exposes `info`, `validate`, `list_projects`, `show_project`, `resolve_path`, `init`, `add_project`, `update_project` and `remove_project`.

## Quickstart

Install the package into a workspace tool layer and validate it:

```sh
mkdir -p .automata/tools/workspace
cp tool.toml workspace_tool.py .automata/tools/workspace/
automata extensions tools validate --root .
```

In a Python terminal, initialize or inspect the workspace:

```python
automata.workspace.init()
automata.workspace.info()
automata.workspace.resolve_path("crates/automata-agent/src/lib.rs")
```

## Documentation

- Manifest and tool contracts: [tool.toml](tool.toml), [workspace_tool.py](workspace_tool.py)
- Umbrella docs: [extensions](../automata/docs/extensions.md), [repl terminals](../automata/docs/repl-terminals.md), [install](../automata/docs/install.md), [configuration](../automata/docs/configuration.md)

## Contributing

Use Angular commit messages with a DCO `Signed-off-by:` trailer (`git commit -s`), and open PRs against `dev`. See [CONTRIBUTING.md](CONTRIBUTING.md), [GOVERNANCE.md](GOVERNANCE.md) and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

Install hooks with `bash scripts/install-hooks.sh`. Run `bash scripts/ci/gates.sh`, `bash scripts/gates/config.sh` and `python3 scripts/ci/hygiene.py` before review; a missing tool is exit 2, never green. GitHub Actions workflows are currently disabled.

## Security

Follow [SECURITY.md](SECURITY.md) to report vulnerabilities; do not open a public issue for an exploitable defect.

## License

Licensed under MIT OR Apache-2.0. See [LICENSE-MIT](LICENSE-MIT) and [LICENSE-APACHE](LICENSE-APACHE).
