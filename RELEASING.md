# Releasing PRism

A release is a version bump, a changelog entry and a tag on `main`. Until PRism is on PyPI,
that tag is also how people install it.

## Steps

1. **Green baseline.** On `main`, `make check && make test` passes and the working tree is
   clean.

2. **Bump the version.** `pyproject.toml` holds the only version number:

   ```bash
   grep '^version' pyproject.toml
   ```

   Set it to `X.Y.Z`. Nothing else in the repository carries the version, so there is
   nothing else to update — `prism` has no `--version` flag, and the package metadata is
   read from `pyproject.toml`.

3. **Write the changelog.** Add `## [X.Y.Z] - YYYY-MM-DD` to `CHANGELOG.md` with the real
   date (`date +%F`). Sections in order: Added, Changed, Fixed, Removed. Only what actually
   landed; a changelog is not a plan. The file is created on the first release.

4. **Commit, tag and push.** Only after `make check && make test` passes again:

   ```bash
   git add pyproject.toml CHANGELOG.md
   git commit -m "chore: release vX.Y.Z"
   git tag -a vX.Y.Z -m "PRism vX.Y.Z"
   git push origin main
   git push origin vX.Y.Z
   ```

5. **Publish the release.** Use the changelog section as the body:

   ```bash
   gh release create vX.Y.Z --title "PRism vX.Y.Z" --notes-file <(sed -n '/^## \[X\.Y\.Z\]/,/^## \[/p' CHANGELOG.md | sed '$d')
   ```

   Leave the assets empty: the release is the repository at that tag.

6. **Verify rather than assume:**

   ```bash
   git tag --points-at HEAD
   gh release view vX.Y.Z --json tagName,url,isDraft,isPrerelease
   ```

   The tag must point at the release commit and `isDraft` must be `false`.

## Installing a release

There is no PyPI package yet, so the package is installed from git:

```bash
uv tool install --from git+https://github.com/BorjaIP/prism prism
```

Pin a tag when you want a fixed version:

```bash
uv tool install --from git+https://github.com/BorjaIP/prism@vX.Y.Z prism
```

`uv tool list` shows the installed version. `uv tool upgrade prism` moves to the latest
tag once the source is pinned to a branch or the default.

## Versioning rules

Semantic versioning on the release:

- `MAJOR` for a change that breaks the CLI arguments, `config.toml` keys or a key binding
  people rely on.
- `MINOR` for a new panel, a new key binding, a new config field or a new AI backend.
- `PATCH` for a fix that changes no interface.

Pre-1.0 releases follow the same rule; `0.x` does not make a breaking change free.

## What a release does not carry

- **Your config and cache.** `~/.config/prism/` and `~/.cache/prism/` are per-user outputs
  of running the app. They are never packaged or committed.
- **Your token.** `GITHUB_TOKEN` lives in the environment of whoever runs PRism. A release,
  an issue or a screenshot never carries one.
