"""Verify the style reference control and every preview at gallery widths."""
import json
import os
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

root = Path(__file__).resolve().parents[1]
refs = json.loads((root / 'examples/style-references.json').read_text())
url = os.environ.get('REPORT_STUDIO_URL') or (root / 'docs/index.html').as_uri()
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.environ.get('CHROMIUM_BIN'), args=['--no-sandbox'])
    for width in (1440, 390):
        page = browser.new_page(viewport={'width': width, 'height': 900}, reduced_motion='reduce')
        failures = []
        page.on('pageerror', lambda error: failures.append(str(error)))
        for ident, ref in refs.items():
            page.goto(url + '#' + ident)
            button = page.locator('#referenceLink' if 'url' in ref else '#referenceArtBtn')
            expect(button).to_be_visible()
            expect(button).to_have_text('参考网站 ↗' if 'url' in ref else '原创风格')
            first = page.locator('#actions :is(button,a):visible').first
            expect(first).to_have_attribute('id', 'referenceLink' if 'url' in ref else 'referenceArtBtn')
            if 'url' in ref:
                expect(button).to_have_attribute('href', ref['url'])
                expect(button).to_have_attribute('target', '_blank')
            else:
                button.click()
                expect(page.locator('#referenceArt')).to_be_visible()
                expect(page.locator('#referenceName')).to_have_text(ref['name'])
                assert page.locator('#referenceDiagram rect').count() > 1
                page.keyboard.press('Escape')
                expect(page.locator('#referenceArt')).not_to_be_visible()
            page.locator('#guideBtn').click()
            expect(page.locator('#guideReferenceNotes dt')).to_have_count(6 if 'url' in ref else 7)
            expect(page.locator('#guideReferenceNotes')).to_contain_text('字体字号')
            expect(page.locator('#guideReferenceNotes')).to_contain_text(ref['name'])
            page.keyboard.press('Escape')
            expect(page.locator('#guide')).not_to_be_visible()
            preview = page.frame_locator('#report')
            marker = preview.locator('.hero' if ident in ('blue-teal', 'cobalt', 'forest') else '#' + ident)
            expect(marker).to_be_visible()
            expect(preview.locator('.deep-evidence-panel:visible')).to_have_count(1)
            expect(preview.locator('.deep-phases:visible')).to_have_count(1)
            expect(preview.locator('.deep-phase:visible')).to_have_count(4)
            expect(preview.locator('.deep-flow-graphic:visible svg')).to_have_count(1)
            numbers=preview.locator('.deep-evidence-panel:visible').inner_text()
            for value in ('48','43','40','36','32','29'):
                assert value in numbers, (ident,value)
            toggle=preview.locator('.deep-data-toggle:visible')
            if toggle.count():
                toggle.click()
                expect(toggle).to_have_attribute('aria-expanded','true')
                expect(preview.locator('.deep-evidence-panel:visible .deep-table')).to_be_visible()
                toggle.click()
                expect(toggle).to_have_attribute('aria-expanded','false')
            zoom=preview.locator('.deep-board-tools:visible').get_by_role('button',name='放大',exact=True)
            if zoom.count():
                zoom.click()
                expect(preview.locator('.deep-board-output:visible')).to_have_text('125%')
                preview.locator('.deep-board-tools:visible').get_by_role('button',name='适应宽度',exact=True).click()
                expect(preview.locator('.deep-board-output:visible')).to_have_text('适应宽度')
            expect(preview.locator('.deep-evidence-panel:visible')).to_have_css('animation-name','none')
            if ident == 'workbuddy':
                for key, heading in [('evidence', '时效改善，效果仍需验证'), ('workflow', '规则分流，人工兜底'), ('summary', '采购异常处理试点复盘')]:
                    tab = preview.locator(f'[data-wb="{key}"]')
                    tab.click() if width == 1440 else tab.press('Enter')
                    expect(tab).to_have_attribute('aria-pressed', 'true')
                    expect(preview.locator(f'[data-wb-sheet="{key}"] h2')).to_have_text(heading)
                    expect(preview.locator('[data-wb-sheet]:visible')).to_have_count(1)
                expect(preview.locator('.wb-sheet')).to_have_css('animation-name', 'none')
                expect(preview.locator('#workbuddy .wb-kpi-strip .stat')).to_have_count(3)
                expect(preview.locator('#workbuddy .wb-guard-grid .wb-guard')).to_have_count(2)
                expect(preview.locator('#workbuddy .wb-next-links a')).to_have_count(3)
                for selector in ('#wb-title', '#wb-data-title', '#workbuddy .wb-board .flow text'):
                    assert 'PingFang SC' in preview.locator(selector).first.evaluate("(e)=>getComputedStyle(e).fontFamily")
                expect(preview.locator('#wb-flow-title')).to_have_css('font-weight', '400')
            actual = marker.evaluate("""e=>({document:document.documentElement.scrollWidth, viewport:innerWidth,
                                           body:document.body.scrollWidth})""")
            if actual['document'] > actual['viewport'] + 1:
                failures.append((ident, width, actual))
            if not page.evaluate('document.documentElement.scrollWidth <= innerWidth + 1'):
                failures.append((ident, width, 'outer horizontal overflow'))
        page.goto(url + '#typography/zh')
        expect(page.locator('#referenceArtBtn')).not_to_be_visible()
        expect(page.locator('#referenceLink')).not_to_be_visible()
        assert not failures, failures
        page.close()
    browser.close()
print('29 styles × 2 widths: reference controls, reference diagrams, and no side overflow.')
