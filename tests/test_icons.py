"""どのページもアプリのアイコン(favicon・apple-touch-icon)を読み込み、ビルド後の URL で取れることを確認する。"""

from __future__ import annotations

import re

import pytest
from conftest import discover_pages
from playwright.sync_api import Browser

RELS = ["icon", "apple-touch-icon"]


@pytest.mark.parametrize("path", discover_pages())
def test_page_has_app_icons(browser: Browser, base_url: str, path: str):
    context = browser.new_context()
    try:
        context.route(re.compile(r"^https://fonts\.(googleapis|gstatic)\.com/"), lambda route: route.abort())
        page = context.new_page()
        page.goto(f"{base_url}/{path}", wait_until="domcontentloaded")
        for rel in RELS:
            href = page.eval_on_selector(f'link[rel="{rel}"]', "el => el.href")
            res = context.request.get(href)
            assert res.ok, f"{path} の {rel} が取れない: {href}"
            assert len(res.body()) > 0
    finally:
        context.close()
