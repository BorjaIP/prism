from __future__ import annotations

from datetime import UTC, datetime

from rich.text import Text
from textual.message import Message
from textual.widget import Widget
from textual.widgets import DataTable

from prism.components.blocks.badges import CI_ICONS, REVIEW_ICONS, STATE_COLORS
from prism.models import PRSummary


def _relative_time(dt: datetime) -> str:
    now = datetime.now(tz=UTC)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=UTC)
    delta = now - dt
    seconds = int(delta.total_seconds())
    if seconds < 60:
        return f"{seconds}s"
    minutes = seconds // 60
    if minutes < 60:
        return f"{minutes}m"
    hours = minutes // 60
    if hours < 24:
        return f"{hours}h"
    days = hours // 24
    if days < 30:
        return f"{days}d"
    months = days // 30
    return f"{months}mo"


class PRListWidget(Widget):
    """DataTable showing a list of pull requests."""

    BORDER_TITLE = "Recently Reviewed"

    class PRSelected(Message):
        """Posted when the user presses Enter on a PR row."""

        def __init__(self, summary: PRSummary, source_id: str) -> None:
            super().__init__()
            self.summary = summary
            self.source_id = source_id

    class PRHighlighted(Message):
        """Posted when the cursor moves to a new PR row (for preview updates)."""

        def __init__(self, summary: PRSummary, source_id: str) -> None:
            super().__init__()
            self.summary = summary
            self.source_id = source_id

    def __init__(self, widget_id: str = "pr-list-widget") -> None:
        super().__init__(id=widget_id)
        self._summaries: list[PRSummary] = []

    # Column labels and the widths that never change; Title absorbs the rest.
    _COLUMN_LABELS = ("Updated", "#", "Title", "Repo", "CI", "Review")
    _FIXED_WIDTHS = (7, 5, 16, 2, 6)
    # Row-label column plus DataTable's own cell padding, measured rather than
    # guessed: without it the table overflows by 11 cells and grows a horizontal
    # scrollbar that sits on top of the last row.
    _TABLE_CHROME = 13

    def compose(self):
        yield DataTable(cursor_type="row", zebra_stripes=True)

    def on_mount(self) -> None:
        self._rebuild()

    def on_resize(self) -> None:
        """Re-fit the columns to the panel width."""
        self._rebuild()

    def on_focus(self) -> None:
        """Forward focus to the inner DataTable so Enter/arrows work."""
        self.query_one(DataTable).focus()

    def _title_width(self) -> int:
        """Width left for the Title column once the other columns and padding fit."""
        fixed = sum(self._FIXED_WIDTHS) + 2 * len(self._COLUMN_LABELS)
        return max(20, self.size.width - self._TABLE_CHROME - fixed)

    def _rebuild(self) -> None:
        """Rebuild the table: columns sized to the panel, then the current rows."""
        from textual.css.query import NoMatches

        try:
            table = self.query_one(DataTable)
        except NoMatches:
            return
        cursor = table.cursor_row
        table.clear(columns=True)
        widths = [*self._FIXED_WIDTHS[:2], self._title_width(), *self._FIXED_WIDTHS[2:]]
        for label, width in zip(self._COLUMN_LABELS, widths, strict=True):
            table.add_column(Text(label, style="bold"), width=width)

        for summary in self._summaries:
            ci_icon, ci_color = CI_ICONS.get(summary.checks_status or "", ("·", "dim"))
            review_icon, review_color = REVIEW_ICONS.get(summary.review_state or "", ("·", "dim"))
            table.add_row(
                _relative_time(summary.updated_at),
                Text(str(summary.number), style=STATE_COLORS.get(summary.state, "white")),
                Text(summary.title, no_wrap=True, overflow="ellipsis"),
                Text(summary.repo_slug.split("/")[-1], no_wrap=True, overflow="ellipsis"),
                Text(ci_icon, style=ci_color),
                Text(review_icon, style=review_color),
            )

        if 0 < cursor < len(self._summaries):
            table.move_cursor(row=cursor)

    def load(self, summaries: list[PRSummary]) -> None:
        """Replace the table rows with a new list of summaries."""
        self._summaries = summaries
        self._rebuild()

    def on_data_table_row_highlighted(self, event: DataTable.RowHighlighted) -> None:
        idx = event.cursor_row
        if 0 <= idx < len(self._summaries):
            self.post_message(self.PRHighlighted(self._summaries[idx], self.id or ""))

    def on_data_table_row_selected(self, event: DataTable.RowSelected) -> None:
        idx = event.cursor_row
        if 0 <= idx < len(self._summaries):
            self.post_message(self.PRSelected(self._summaries[idx], self.id or ""))

    def on_key(self, event) -> None:
        table = self.query_one(DataTable)
        if event.key == "j":
            table.action_cursor_down()
            event.stop()
        elif event.key == "k":
            table.action_cursor_up()
            event.stop()
