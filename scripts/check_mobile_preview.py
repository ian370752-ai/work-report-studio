"""Exercise sample previews over normal URLs with object URLs / embedded pages blocked."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from pathlib import Path
import json
import os
import threading
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
refs = json.loads((ROOT / 'examples/style-references.json').read_text())

class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

server = ThreadingHTTPServer(('127.0.0.1', 0), partial(QuietHandler, directory=ROOT / 'docs'))
thread = threading.Thread(target=server.serve_forever, daemon=True)
thread.start()
url = os.environ.get('REPORT_STUDIO_URL') or f'http://127.0.0.1:{server.server_port}/'
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get('CHROMIUM_BIN'), args=['--no-sandbox'])
        page = b.new_page(viewport={'width':390,'height':844}, is_mobile=True, has_touch=True)
        page.add_init_script("URL.createObjectURL = ()=>{throw new Error('Object URLs unavailable in this browser')}")
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        for name in refs:
            page.goto(url + '#' + name)
            preview = page.frame_locator('#report')
            expect(preview.locator('.deep-evidence-panel:visible')).to_have_count(1)
            expect(page.locator('#previewNotice')).not_to_be_visible()
            assert '/previews/' in page.locator('#report').get_attribute('src')
        page.goto(url + '#feishu-download')
        page.locator('#plainOpen').click()
        expect(page.locator('#sky-title')).to_be_visible()
        assert not errors, errors
        page.close()
        blocked = b.new_page(viewport={'width':390,'height':844}, is_mobile=True)
        blocked.route('**/previews/**', lambda route: route.abort() if route.request.frame.parent_frame else route.continue_())
        blocked.goto(url + '#feishu-download')
        expect(blocked.locator('#previewStatus')).to_contain_text('可以直接打开样例', timeout=7000)
        blocked.locator('#previewFallback').click()
        expect(blocked.locator('#sky-title')).to_be_visible()
        blocked.close()
        b.close()
    print('All 29 same-site previews rendered at 390px with Blob blocked; direct preview and frame-blocked fallback pass.')
finally:
    server.shutdown()
    server.server_close()
