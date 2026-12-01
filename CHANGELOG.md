# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this
project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.2.0] - 2026-12-01

### Added

- A prism mark (`assets/prism.svg`) and three real captures of the app in the README:
  the review workspace, the PR browser and the inline comment composer.
- `DiffService.first_commentable_line()`: the line number of the first added line in a
  patch, used to pre-fill the comment composer so a comment targets a line GitHub will
  accept.
- `.github/workflows/tests.yml`: `ruff` and the full suite on every push to `main` and
  every pull request.
- `tab` switches between Recently Reviewed and Review Requested. The tabs were only
  reachable with the mouse before.
- `docs/roadmap.md`: the queue-at-scale problem, the three directions it opens and the
  debt that has to be paid either way.

### Fixed

- **Opening a PR whose files have no `sha` crashed the fetch.** PyGithub returns `None`
  for `File.sha` on some responses, and the model rejected it; the PR could not be opened
  at all.
- **Inline comments were always posted at line 0**, which GitHub rejects with a 422. The
  composer now shows the target line in an editable field, defaults to the first changed
  line and refuses to submit a non-positive number.
- The PR list table overflowed its panel, pushing the CI and review columns off-screen.
  Columns are now sized to the panel on every resize, with the title ellipsised.
- `Github(token)` → `Github(auth=Auth.Token(token))`, removing the deprecation warning
  from PyGithub 2.x.

### Changed

- **The default theme is now the site palette**: `prism-dark` uses a `#0a0a0a` ground,
  `#d4d4d4` text and `#de73be` as the single interactive accent, and sets the cursor,
  button and scrollbar variables so the accent never lands under dark text. `prism-light`
  keeps a pink accent at `#b8338f`.
- README rebuilt around what the tool is for: the queue, the workspace, the keys, the AI
  pass, the configuration and the limits, in that order.
- `pyproject.toml` requires `textual>=8` instead of `>=0.60`, matching what the code and
  the tests are actually verified against.
- 286 tests (was 272).

## [0.1.0] - 2026-04-22

First version: PR browser with recently reviewed and review requested tabs, the four-panel
review workspace, inline comments and replies, approve and request changes, the Claude AI
pass with disk cache, seven themes plus base16 detection, and the command palette.
