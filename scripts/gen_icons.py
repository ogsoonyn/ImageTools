"""アプリのアイコン(favicon・iPhone のホーム画面用)を、元絵 icons/app-icon.svg からまとめて作る。

    uv run python scripts/gen_icons.py

Chromium はテストと同じものを使う(tests/README.md を参照)。

SVG の光彩(ぼかし)をそのまま描くため、Playwright の Chromium で描画する。
元絵は光彩のぶん周りに透明な余白が多いので、まず絵柄ぎりぎりで切り抜き、どのアイコンも絵柄を大きく見せる。
- favicon.ico(16 / 32 / 48): 透過のまま、余白 2% だけ残して収める
- apple-touch-icon.png(180): iOS は透過部分を黒で塗るので白地にする。角丸で切られる分だけ余白 5% を残す
"""

from __future__ import annotations

import base64
import os
import struct
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
ICONS = ROOT / "icons"

# ブラウザ内で SVG を 1024px に描き、不透明な範囲で切り抜いてから各サイズへ縮小して PNG(data URL)で返す
RENDER = """
async ({ svg, jobs }) => {
  const img = new Image();
  img.src = "data:image/svg+xml;base64," + svg;
  await img.decode();
  const S = 1024;
  const src = new OffscreenCanvas(S, S);
  const sc = src.getContext("2d");
  sc.drawImage(img, 0, 0, S, S);
  const { data } = sc.getImageData(0, 0, S, S);
  let [l, t, r, b] = [S, S, -1, -1];
  for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) {
    if (data[(y * S + x) * 4 + 3] <= 8) continue;
    l = Math.min(l, x); t = Math.min(t, y); r = Math.max(r, x); b = Math.max(b, y);
  }
  const w = r - l + 1, h = b - t + 1;
  const out = [];
  for (const { size, inner, background } of jobs) {
    const c = new OffscreenCanvas(size, size);
    const cc = c.getContext("2d");
    if (background) { cc.fillStyle = background; cc.fillRect(0, 0, size, size); }
    const box = size * inner, k = box / Math.max(w, h);
    cc.imageSmoothingQuality = "high";
    cc.drawImage(src, l, t, w, h, (size - w * k) / 2, (size - h * k) / 2, w * k, h * k);
    const blob = await c.convertToBlob({ type: "image/png" });
    const buf = new Uint8Array(await blob.arrayBuffer());
    let s = ""; for (const v of buf) s += String.fromCharCode(v);
    out.push(btoa(s));
  }
  return out;
}
"""

ICO_SIZES = [16, 32, 48]


def ico(pngs: list[tuple[int, bytes]]) -> bytes:
    """PNG をそのまま入れた ICO を作る(Vista 以降・各ブラウザが読める形式)。"""
    header = struct.pack("<HHH", 0, 1, len(pngs))
    entries, body = b"", b""
    offset = 6 + 16 * len(pngs)
    for size, png in pngs:
        entries += struct.pack("<BBBBHHII", size % 256, size % 256, 0, 0, 1, 32, len(png), offset + len(body))
        body += png
    return header + entries + body


def main() -> None:
    svg = base64.b64encode((ICONS / "app-icon.svg").read_bytes()).decode()
    jobs = [{"size": s, "inner": 0.98, "background": None} for s in ICO_SIZES]
    jobs.append({"size": 180, "inner": 0.9, "background": "#ffffff"})
    with sync_playwright() as p:
        # テストと同じく、手元の Chromium を使うときは PLAYWRIGHT_CHROMIUM_EXECUTABLE で指定できる
        browser = p.chromium.launch(executable_path=os.environ.get("PLAYWRIGHT_CHROMIUM_EXECUTABLE") or None)
        page = browser.new_page()
        results = [base64.b64decode(s) for s in page.evaluate(RENDER, {"svg": svg, "jobs": jobs})]
        browser.close()
    (ICONS / "favicon.ico").write_bytes(ico(list(zip(ICO_SIZES, results[:3]))))
    (ICONS / "apple-touch-icon.png").write_bytes(results[3])
    print("wrote icons/favicon.ico, icons/apple-touch-icon.png")


if __name__ == "__main__":
    main()
