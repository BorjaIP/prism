# Contributing

PRism is small and the rules are short: Python 3.12+, `uv` for everything, ruff for
style, pytest for tests.

## Setup

```bash
git clone https://github.com/BorjaIP/prism
cd prism
uv sync
```

`uv sync` creates `.venv` and installs the runtime and dev dependencies from `uv.lock`.
The lockfile is committed: run `uv add` or `uv remove` instead of editing `pyproject.toml`
by hand.

## Run it

```bash
export GITHUB_TOKEN=<a token with repo read access>
uv run prism
uv run prism owner/repo 142
```

The token is read from the environment on every start and never written to disk. Config
and history live in `~/.config/prism/`, the request cache in `~/.cache/prism/`; both honour
`XDG_CONFIG_HOME` and `XDG_CACHE_HOME`.

The AI pass is optional. It uses the `claude` CLI when it is on `PATH`, or an Anthropic
API key when `ai_backend = "api"` is set in `~/.config/prism/config.toml`.

## Check and test

```bash
make check        # ruff check, ruff format --check, no module docstrings
make test         # fix, then the full suite (unit + smoke)
make test-unit    # unit tests only, no TUI driver
make test-smoke   # end-to-end TUI tests
make fix          # apply ruff's fixes and formatting
```

The suite mocks GitHub and the AI backend: it needs no `GITHUB_TOKEN` and no network, so
it runs the same way on your machine and in CI. CI runs on push to `main` and on every
pull request.

Run `make check && make test` before you open a pull request and paste the real output in
the "How it was verified" section of the template.

## Code

- Code, comments, docstrings and commit messages are in English.
- **No module docstrings.** A triple-quoted string at the top of a `.py` file is rejected
  by `scripts/check_no_module_docstring.py`, which `make check` runs over `prism/` and
  `tests/`. Explain a module in a comment above the code that needs it, or in the function
  docstring that does the work.
- Comments explain why, not what. If a line needs a comment to say what it does, rename
  something instead.
- Keep a new behaviour with its test: a key binding, a config field, a parser branch. The
  test goes next to the area it covers under `tests/`.

## Commits

[Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/):

```
feat(diff): jump between hunks with n and p
fix(github): keep the cached PR list when a request fails
docs(readme): name the token scopes the app needs
test(config): reject an unknown ai_backend value
chore(ci): pin actions/checkout
```

`feat`, `fix`, `docs`, `test`, `refactor`, `chore`. One change per commit; the subject says
what moved, the body says why when it is not obvious.

## Pull requests

- Keep a pull request under ~400 changed lines. Bigger work lands as a chain of smaller
  ones rather than one diff nobody can review.
- Say how you verified it, with the command and its output. "Should work" is not evidence.
- TUI changes carry a screenshot of the affected panel, taken against a public repository.
- Do not paste a `GITHUB_TOKEN`, a private repository name or a personal path into a diff,
  a fixture or a screenshot. Fixtures under `tests/` stay synthetic.

## Security and conduct

Do not open a public issue for a vulnerability: see [SECURITY.md](SECURITY.md). Behaviour
in issues, pull requests and discussions falls under [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
