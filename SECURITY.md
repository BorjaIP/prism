# Security

## Supported versions

The latest release on `main` is the one that gets fixes. Older tags are not patched: the
project is pre-1.0 and a security fix ships as a new tag.

| Version | Supported |
| ------- | --------- |
| 0.1.x   | yes       |

## Report a vulnerability in private

Use GitHub, not a public issue: open the repository's **Security** tab and choose
**Report a vulnerability** (Security Advisories). The report stays visible only to the
maintainer and to you, and it gives us a thread to coordinate the fix.

Include what an attacker gains, the path that gets them there, the version (`pyproject.toml`
or `uv tool list`) and the smallest reproduction you have. A sketch of a fix is welcome but
not required.

If the Security tab is unavailable to you, write to **borja.irpe@gmail.com** with the same
information and `security:` at the start of the subject.

## What matters here

PRism holds a GitHub token and reads pull request contents from it. The properties worth
attacking:

- **The token stays in the environment.** It is read from `GITHUB_TOKEN` at startup and
  passed to the GitHub client in memory. PRism does not write it to disk, into a config
  file, a cache entry or a history entry. A path that persists it — a log line, a crash
  dump, an error message that echoes the request headers — is a vulnerability.
- **Config and history stay under `~/.config/prism/`.** `config.toml`, `history.json` and
  `themes/` live there. Nothing else belongs in that directory, and nothing there is
  uploaded.
- **The cache stays under `~/.cache/prism/`.** Pull requests, diffs and AI answers are
  cached there in plain text, readable by the user who owns the file. A path that writes
  outside it, or that serves one repository's cached data to another, is a vulnerability.
- **The diff leaves the machine only when the AI pass is on.** That pass sends the diff to
  the `claude` CLI or to the Anthropic API, depending on `ai_backend`. It is a documented
  behaviour and it is off until you configure it; a path that sends anything when it is
  off, or that sends more than the diff — the token, other repositories, the whole
  directory — is a vulnerability.
- **Command execution.** The AI pass runs the `claude` CLI. Arguments taken from a PR
  title, a branch name or a diff that reach a shell unescaped count as a vulnerability.

Out of scope: a GitHub response that contains whatever its author wrote, a model that
returns a wrong review, a compromised third-party CLI or token, and anything that needs
write access to your home directory before the attack starts.

## Disclosure

Do not publish details before a fix ships. We will confirm the report, tell you whether we
consider it a vulnerability, and agree with you on a date — the fix first, then the
advisory, with credit if you want it. If a fix is not possible in a reasonable window, we
will say so and take the report public with you rather than leave it hanging.

## Tokens in the wrong place

If a token has been written into an issue, a screenshot, a fixture or a cache file, treat
it as compromised: revoke it on GitHub, create a new one, then report the path that let it
in. A redacted shape of the data is always enough to explain a bug.
