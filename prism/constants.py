from __future__ import annotations

import os
import re
from pathlib import Path

# ── XDG Base Directory paths ──────────────────────────────────────────────────
# https://specifications.freedesktop.org/basedir/latest/
# XDG_CONFIG_HOME defaults to ~/.config, XDG_CACHE_HOME defaults to ~/.cache.

_xdg_config = Path(os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config")
_xdg_cache = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache")

PRISM_CONFIG_DIR: Path = _xdg_config / "prism"
PRISM_CACHE_DIR: Path = _xdg_cache / "prism"

CONFIG_FILE: Path = PRISM_CONFIG_DIR / "config.toml"
HISTORY_FILE: Path = PRISM_CONFIG_DIR / "history.json"
THEMES_DIR: Path = PRISM_CONFIG_DIR / "themes"

# ── App ───────────────────────────────────────────────────────────────────────

APP_TITLE = "PRism"
CSS_PATH = Path(__file__).parent / "style" / "prism.tcss"

# ── GitHub ────────────────────────────────────────────────────────────────────

GITHUB_PR_URL_RE = re.compile(r"https?://github\.com/([^/]+/[^/]+)/pull/(\d+)")

# ── PR list screen tab IDs ────────────────────────────────────────────────────

TAB_RECENT = "tab-recent"
TAB_REVIEW = "tab-review"

# ── Review screen panel layout ────────────────────────────────────────────────

PANEL_CYCLE: list[str | None] = [None, "diff", "comments"]

DIFF_EXPANDED_WIDTH = "4fr"
DIFF_NORMAL_WIDTH = "1fr"
COMMENTS_EXPANDED_WIDTH = 32
COMMENTS_NORMAL_WIDTH = 42

# ── AI analysis ───────────────────────────────────────────────────────────────

AI_MAX_PATCH_CHARS = 8_000
AI_MAX_BODY_CHARS = 2_000
AI_MAX_TOKENS = 1_024
AI_CLI_TIMEOUT = 60  # seconds

# ── History ───────────────────────────────────────────────────────────────────

HISTORY_MAX_ENTRIES = 50
HISTORY_BODY_EXCERPT_LEN = 500

# ── PR list cache ─────────────────────────────────────────────────────────────

PR_LIST_CACHE_TTL = 3600  # seconds — how long fetched data stays in cache (1 h)
PR_LIST_STALE_AFTER = 300  # seconds — age at which the ↻ stale indicator appears (5 min)

# ── Diff rendering ────────────────────────────────────────────────────────────

DEFAULT_DIFF_WIDTH = 120

# ── Comment display ───────────────────────────────────────────────────────────

COMMENT_PREVIEW_MAX_LEN = 80

# ── Brand palette ─────────────────────────────────────────────────────────────
# The same tokens the personal site uses (assets/scss/custom.scss): near-black
# ground, soft greys for text, one pink accent for anything interactive.

BRAND_BG = "#0a0a0a"
BRAND_SURFACE = "#141414"
BRAND_PANEL = "#1c1c1c"
BRAND_TEXT = "#d4d4d4"
BRAND_PINK = "#de73be"
BRAND_PLUM = "#c58bc0"
BRAND_PINK_LIGHT = "#b8338f"
BRAND_GREEN = "#5bdc6b"
BRAND_RED = "#e5412d"
BRAND_YELLOW = "#ffd23f"
BRAND_CYAN = "#7ee0ff"
