## What changed

<!-- One paragraph. Name the files or the behaviour that moved, not the intention. -->

## Why

<!-- The problem this solves. `Closes #123` if there is an issue. -->

## How it was verified

<!-- Paste the command and its real output. A promise is not evidence. -->

```console
$ make check && make test
# last lines of the actual output
```

## Screenshot

<!-- TUI changes only: a capture of the panel before and after, with private repositories
     and tokens blurred or replaced by a public repo. Delete this section otherwise. -->

## Checklist

- [ ] `make check` passes (ruff check, ruff format --check, no module docstrings)
- [ ] `make test` passes, or `make test-unit` when the change cannot affect the TUI
- [ ] No new module docstring in `prism/` or `tests/`
- [ ] No token, private repository name or personal path in the diff, the fixtures or the screenshot
- [ ] The diff stays under ~400 changed lines; a bigger change is split into reviewable commits
