#!/usr/bin/env python3
"""
Trip Monogatari Wiki Builder (v3 — Astro Content Collections)
Delegates to `tools/sync_wiki_content.py` to generate verified Markdown articles
inside `wiki/src/content/` for the static-first Astro + MDX + Pagefind wiki.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sync_wiki_content import main as sync_main  # noqa: E402


if __name__ == "__main__":
    raise SystemExit(sync_main())
