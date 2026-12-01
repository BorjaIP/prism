from __future__ import annotations

import shutil
import subprocess

from rich.text import Text

from prism.constants import DEFAULT_DIFF_WIDTH


class DiffService:
    """Diff rendering: syntax-highlighted via delta, or plain +/- fallback."""

    @staticmethod
    def first_commentable_line(patch: str | None) -> int:
        """Return the new-file line number of the first added line in *patch*.

        GitHub only accepts inline comments on lines that appear in the diff, and
        the review composer needs a sane default when the diff cursor is not
        tracked. Returns the first ``+`` line of the first hunk, or the hunk's
        start line if the patch only removes lines, or 1 when there is no patch.
        """
        if not patch:
            return 1

        new_line = 0
        for raw in patch.splitlines():
            if raw.startswith("@@"):
                header = raw.split("@@")[1].strip() if "@@" in raw[2:] else raw[2:].strip()
                target = next((part for part in header.split() if part.startswith("+")), "")
                start = target[1:].split(",")[0]
                new_line = int(start) if start.isdigit() else 1
                continue
            if new_line == 0 or raw.startswith("+++") or raw.startswith("---"):
                continue
            if raw.startswith("+"):
                return new_line
            if raw.startswith("-"):
                continue
            new_line += 1
        return max(new_line, 1)

    @staticmethod
    def _delta_available() -> bool:
        return shutil.which("delta") is not None

    @staticmethod
    def _render_plain(patch: str) -> Text:
        text = Text()
        for line in patch.splitlines(keepends=True):
            if line.startswith("+++") or line.startswith("---"):
                text.append(line, style="bold")
            elif line.startswith("@@"):
                text.append(line, style="cyan")
            elif line.startswith("+"):
                text.append(line, style="green")
            elif line.startswith("-"):
                text.append(line, style="red")
            else:
                text.append(line)
        return text

    @staticmethod
    def _render_with_delta(patch: str, width: int) -> Text:
        result = subprocess.run(
            [
                "delta",
                "--paging=never",
                "--no-gitconfig",
                f"--width={width}",
            ],
            input=patch.encode(),
            capture_output=True,
            timeout=10,
        )
        if result.returncode == 0 and result.stdout:
            return Text.from_ansi(result.stdout.decode())
        return DiffService._render_plain(patch)

    @staticmethod
    def render(patch: str, width: int = DEFAULT_DIFF_WIDTH) -> Text:
        """Render a unified diff patch as styled Rich Text.

        Tries to use `delta` for syntax-highlighted output.
        Falls back to basic +/- coloring if delta is not installed.
        """
        if not patch:
            return Text("(no diff available)", style="dim")

        if DiffService._delta_available():
            return DiffService._render_with_delta(patch, width)
        return DiffService._render_plain(patch)
