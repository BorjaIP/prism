# Roadmap

Where PRism is, what is missing, and the case for each direction. Ordered by what the
problem actually is, not by what is fun to build.

## The problem

Review load grew faster than review tooling. A reviewer at a company with an active
platform team sees hundreds of open review requests; every one of them arrives as a
browser tab, a Slack ping or a notification, and the expensive part is not reading the
diff — it is **deciding where to spend the next twenty minutes**.

PRism today answers *"read this PR well"*. It does not yet answer *"which one, and can I
get through twelve of them before lunch"*. Everything below follows from that gap.

## Where 0.2.0 stands

| Area | State |
|---|---|
| Triage | A flat list of review requests, sorted by last update. No ranking, no filters, no bulk action |
| Reading | File tree, diff, thread and AI read, four panels, keyboard only |
| Writing | Inline comment, reply, approve, request changes, post the AI suggestion |
| AI | One file at a time, Claude Code or the Anthropic API, cached per file revision |
| Forges | GitHub only, through PyGithub directly |
| Surfaces | One TUI, one entry point, no scriptable output |
| Distribution | `uv tool install` from git, no PyPI, no tags, no releases |
| Quality | 281 tests, CI on push and PR, `ruff` on every change |

## Now — make the queue the unit of work

The cheapest change with the largest effect, and the only one that does not need a new
surface.

1. **Rank the list, do not just sort it.** A score from what is already in the payload:
   files touched, additions/deletions, CI state, age, whether you have approved a PR in
   that repository before. Show the score and let `1`–`5` filter by band.
2. **Precompute the AI pass for the queue.** Today the AI only runs after you open a
   file. Run it over the list instead (`summary + risk` per PR, one call each, cached) and
   the loader becomes "the ten PRs that deserve you today".
3. **Triage mode.** `t` from the list: one PR, one line of summary, `a` approve, `r`
   request changes, `s` skip, `o` open the workspace. No diff unless you ask for it.
4. **A daily number.** "12 waiting · 4 need you · 8 can wait" on the list header, computed
   from the score, so a session has an end.

Effort: small. Each item is a service function plus a widget; the data is already fetched.

## Next — one core, several clients

The lesson worth copying from [Medha](https://github.com/BorjaIP/medha): define the
contract once, then let every surface be a thin client of it. PRism already has the
layers for this — `services/` imports no Textual — but nothing exposes it.

- **`prism --json`.** `prism list --json`, `prism show owner/repo#123 --json`,
  `prism review owner/repo#123 --json`. Guarantees that scripts, editors and agents can
  consume PRism without a human in the loop.
- **An MCP server (or a Hermes plugin).** Four tools — `list_review_requested`,
  `pr_context`, `ai_review`, `post_review` — so Claude Code, Codex or Hermes can do the
  first pass and PRism is where the human accepts it. This is the only version of
  "the world changed" that ends with fewer hours of review, not more, because the agent's
  read is auditable and the POST stays behind a human key.
- **A GitHub Action.** Run the AI pass on every PR and post one comment: summary, risk,
  where to look first. Cheap to build, and it meets reviewers where they already are.

Effort: medium for the JSON surface and the plugin, small for the Action.

## Later — more forges, more models

- **A `Forge` protocol.** `github.py` is 350 lines of PyGithub calls behind one class.
  Extracting `list_review_requested`, `fetch_pr`, `post_comment`, `submit_review` behind
  an interface makes GitLab (still the second-largest forge) and GitHub Enterprise a
  driver instead of a fork.
- **Pluggable AI.** `claude_code` and `api` are two branches in one method. A provider
  protocol (`command` with a prompt on stdin, `http` with an OpenAI-compatible body) would
  cover Codex, Ollama and anything self-hosted, and would let the model be chosen per
  file instead of per install.
- **A whole-PR read.** Per-file analysis misses the shape of the change. One call over
  the file list plus the body, then per-file detail on demand.

Effort: medium each, and none of them urgent while the queue is still flat.

## Cheap wins, no debate

- Render the PR description as Markdown in the preview (it is raw text today).
- A line cursor in the diff, so `c` targets the line under the cursor (today it pre-fills
  the first changed line and asks).
- A filter prompt on the list (`/`): mine, CI failing, approved, small.
- tmux integration in the README: `display-popup -E prism` next to an editor.

## What not to do

- **Do not rebuild the UI in the browser.** The terminal is where the tests, the editor
  and `git` already are; a web client doubles the surface for nothing.
- **Do not chase every forge at once.** One interface, one second driver, and only then a
  third.
- **Do not become a dashboard.** Counts and charts are Medha's job. PRism is a queue you
  clear.

## Known debt

| Item | Why it matters |
|---|---|
| `github_token`, `default_repo`, `refresh_interval_seconds` are in the config model but read nowhere | Users configure values that do nothing. Delete them or wire them |
| `DiffViewer.current_line` always returns 0 | Inline comments cannot target the cursor |
| `fetch_my_prs` and `PRBrowserSection` are unused by the UI | Half-built "my PRs" tab; finish or remove |
| `os._exit(0)` at the end of `cli.py` | Hides shutdown errors from non-daemon workers |
| Dependency bounds are wide (`textual>=0.60,<9`) | A Textual minor bump already broke one smoke test in a full-suite run; CI catches it now, a range pin keeps it out |
| No tags, no releases, not on PyPI | Installing means pinning a commit from git |
