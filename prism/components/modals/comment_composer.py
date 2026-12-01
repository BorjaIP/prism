from __future__ import annotations

from textual.app import ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal, Vertical
from textual.screen import ModalScreen
from textual.widgets import Button, Input, Static, TextArea

from prism.models import Comment


class CommentComposerScreen(ModalScreen[Comment | None]):
    """Modal screen for composing a PR review comment."""

    BINDINGS = [
        Binding("escape", "cancel", "Cancel", show=False),
        Binding("ctrl+s", "submit", "Submit", show=False),
    ]

    def __init__(self, file_path: str, line_number: int, default_line: int | None = None) -> None:
        super().__init__()
        self._file_path = file_path
        self._line_number = line_number or default_line or 1

    def compose(self) -> ComposeResult:
        with Vertical(id="comment-dialog"):
            yield Static(self._context_text(), id="comment-context")
            yield Input(value=str(self._line_number), type="integer", id="comment-line")
            yield TextArea(id="comment-area")
            yield Static("", id="comment-error")
            with Horizontal(id="comment-buttons"):
                yield Button("Submit", id="btn-submit", variant="primary")
                yield Button("Cancel", id="btn-cancel", variant="default")

    def on_mount(self) -> None:
        self.query_one("#comment-area", TextArea).focus()

    def _context_text(self) -> str:
        return f"Commenting on `{self._file_path}` line {self._line_number}"

    def on_input_changed(self, event: Input.Changed) -> None:
        value = event.value.strip()
        if value.lstrip("-").isdigit():
            self._line_number = int(value)
            self.query_one("#comment-context", Static).update(self._context_text())

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "btn-submit":
            self.action_submit()
        elif event.button.id == "btn-cancel":
            self.action_cancel()

    def action_submit(self) -> None:
        body = self.query_one("#comment-area", TextArea).text.strip()
        if not body:
            self.query_one("#comment-error", Static).update("Comment cannot be empty.")
            return
        raw_line = self.query_one("#comment-line", Input).value.strip()
        if not raw_line.lstrip("-").isdigit() or int(raw_line) < 1:
            self.query_one("#comment-error", Static).update("Line must be a positive number.")
            return
        self.dismiss(
            Comment(
                file_path=self._file_path,
                line_number=int(raw_line),
                body=body,
            )
        )

    def action_cancel(self) -> None:
        self.dismiss(None)
