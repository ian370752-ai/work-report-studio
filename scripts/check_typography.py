"""Exercise font search and independent choices through the public gallery entry."""
import os
import re
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
URL = os.environ.get("REPORT_STUDIO_URL") or (ROOT / "docs" / "index.html").as_uri()

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.environ.get("CHROMIUM_BIN"), args=["--no-sandbox"])
    for width in (1440, 390):
        page = browser.new_page(viewport={"width": width, "height": 880}, is_mobile=width == 390, has_touch=width == 390)
        errors, external = [], []
        page.on("pageerror", lambda error: errors.append(str(error)))
        if URL.startswith('file:'):
            page.route("http**/*", lambda route: (external.append(route.request.url), route.abort()))
        page.goto(URL + "#typography/zh")
        frame = page.frame_locator("#studio-typography")
        library = frame.locator("#search")
        expect(frame.locator("#count")).to_have_text("35 个中文样本")
        library.fill("中文雅黑")
        expect(frame.locator('.card[data-id="WRzh19"]')).to_be_visible()
        library.fill("雅 黑")
        expect(frame.locator('.card[data-id="WRzh19"]')).to_be_visible()
        library.fill("msyahei")
        frame.locator('.card[data-id="WRzh19"]').click()
        expect(frame.locator("#mix-local")).to_contain_text("微软雅黑")
        expect(frame.locator("#mix-local")).to_have_attribute("data-local-state", "fallback" if os.environ.get("EXPECT_YAHEI_FALLBACK") else re.compile("loaded|fallback"))
        body = frame.locator('[data-pick="body"]')
        body.click()
        search = frame.locator("#picker-search")
        expect(search).to_be_focused()
        # The full English family and the Chinese search shortcut both work.
        search.fill("zhen kai")
        expect(frame.locator('#picker-results [data-id="WRzh35"]')).to_be_visible()
        search.fill("臻楷")
        search.press("ArrowDown")
        expect(frame.locator('#picker-results [data-id="WRzh35"]')).to_be_focused()
        frame.locator('#picker-results [data-id="WRzh35"]').press("Enter")
        expect(body).to_contain_text("霞鹜臻楷")
        expect(frame.locator('[data-pick="head"]')).to_contain_text("微软雅黑")
        assert frame.locator("#subtitle").evaluate("(e) => getComputedStyle(e).fontFamily.startsWith('WRzh35')")
        assert frame.locator("#headline").evaluate("(e) => !getComputedStyle(e).fontFamily.startsWith('WRzh35')")
        assert frame.locator("#subtitle").evaluate("async e => (await document.fonts.load('400 16px WRzh35', e.textContent)).some(f=>f.status==='loaded')")
        for key, q, match in (("en", "tnr", "Times New Roman"), ("num", "jet mono", "JetBrains Mono")):
            frame.locator(f'[data-pick="{key}"]').click()
            search.fill(q)
            expect(frame.locator("#picker-results")).to_contain_text(match)
            search.press("Enter")
            expect(frame.locator(f'[data-pick="{key}"]')).to_contain_text(match)
        frame.locator('[data-pick="en"]').click()
        search.fill("nothing-match-xyz")
        expect(frame.locator("#picker-count")).to_contain_text("没有匹配")
        search.press("Escape")
        expect(frame.locator("#font-picker")).not_to_be_visible()
        # Exercise the clipboard fallback without depending on platform permissions.
        frame.locator("#copy").evaluate("(e) => Object.defineProperty(navigator,'clipboard',{configurable:true,value:undefined})")
        frame.locator("#copy").click()
        snippet = frame.locator("#snippet").input_value()
        assert '--font-zh-title: "Microsoft YaHei"' in snippet and '--font-zh-body: "LXGW ZhenKai Slab GB"' in snippet
        assert frame.locator('html').evaluate("(e)=>e.scrollWidth <= e.clientWidth")
        assert not errors, errors
        assert not external, external
        page.close()
    browser.close()
print("Typography: 35 Chinese samples, independent roles, fuzzy and keyboard selection, CSS, desktop/mobile passed.")
