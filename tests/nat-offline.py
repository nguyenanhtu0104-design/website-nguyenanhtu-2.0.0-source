#!/usr/bin/env python3
"""Offline Chromium layout + compare fixtures; NOT HTTP, visual review, GPU, real devices or Search Console."""
import json, os, re, shutil
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
CSS = (DIST / "assets/css/main.css").read_text(encoding="utf-8")
DATA = json.loads((DIST / "tim-nha/projects.json").read_text(encoding="utf-8"))
JS = (DIST / "assets/js/tim-nha.js").read_text(encoding="utf-8")
PAGES = ["index.html", "cam-nang/the-marq/index.html", "cam-nang/nam-mekong-grand-plaza/index.html", "nghien-cuu/phat-trien-do-thi/index.html"]

def fixture(page, rel, theme=None):
    html = (DIST / rel).read_text(encoding="utf-8")
    html = re.sub(r"<script\b[^>]*>[\s\S]*?</script>|<link\b[^>]*>", "", html, flags=re.I)
    if rel != "tim-nha/index.html":
        html = re.sub(r"<iframe\b[^>]*>[\s\S]*?</iframe>", "", html, flags=re.I)
    page.set_content(html.replace("</head>", "<style>" + CSS + "</style></head>"), wait_until="domcontentloaded")
    if theme:
        page.evaluate("(v)=>document.documentElement.dataset.natTheme=v", theme)

with sync_playwright() as p:
    path = os.environ.get("CHROMIUM_PATH") or (p.chromium.executable_path if Path(p.chromium.executable_path).is_file() else shutil.which("chromium"))
    browser = p.chromium.launch(**({"executable_path": path} if path else {}))
    for width in [320, 390, 768, 1280]:
        ctx = browser.new_context(viewport={"width": width, "height": 844})
        ctx.route("**/*", lambda route: route.abort())
        page = ctx.new_page()
        for rel in PAGES:
            for theme in ["dark", "light"]:
                fixture(page, rel, theme)
                assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1"), (rel, width, theme)
                print("PASS layout", rel, width, theme)
        ctx.close()
    ctx = browser.new_context(viewport={"width":390,"height":844})
    ctx.route("**/*", lambda route: route.abort())
    page = ctx.new_page()
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    fixture(page, "tim-nha/index.html")
    page.evaluate("data=>{window.fetch=async()=>({ok:true,json:async()=>data});document.getElementById('blancaFrame').setAttribute('sandbox','');}", DATA)
    page.evaluate(JS)
    page.wait_for_function("document.getElementById('compare1').options.length>10")
    page.click("#tnOpen")
    for i, slug in enumerate(["artisan-park", "water-point", "salasia-phu-my"], 1):
        page.select_option("#compare"+str(i), slug)
    assert page.locator("#compareResult thead th").count() == 4
    assert page.locator('#compare2 option[value="artisan-park"]').evaluate("e=>e.disabled")
    assert page.locator("#compareShare").is_enabled()
    assert "Quỹ đại lý" in page.locator("#compareResult").inner_text()
    assert "Chưa cập nhật" in page.locator("#compareResult").inner_text()
    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
    assert not errors, errors
    print("PASS compare three projects, dedup, missing data, mobile overflow")
    page.select_option("#compare3", "")
    page.select_option("#compare2", "")
    assert page.locator("#compareShare").is_disabled() and page.locator("#compareResult table").count() == 0
    print("PASS minimum two projects")
    browser.close()
print("PASS 34 offline fixture cases")
