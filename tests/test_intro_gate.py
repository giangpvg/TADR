"""Integration checks for the friendship intro and the study app handoff."""
import functools
import http.server
from pathlib import Path
import shutil
import threading
import unittest

from playwright.sync_api import sync_playwright


class IntroGateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(Path(__file__).resolve().parents[1]))
        cls.server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.playwright = sync_playwright().start()
        executable = shutil.which('google-chrome') or shutil.which('chromium')
        cls.browser = cls.playwright.chromium.launch(headless=True, **({'executable_path': executable} if executable else {}))

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.playwright.stop()
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()

    def setUp(self):
        self.context = self.browser.new_context(viewport={'width': 1366, 'height': 900}, reduced_motion='reduce')
        self.page = self.context.new_page()
        self.errors = []
        self.page.on('pageerror', lambda error: self.errors.append(str(error)))
        self.page.goto(f'http://127.0.0.1:{self.server.server_port}/', wait_until='networkidle')
        self.intro = self.page.frame_locator('#friendshipIntro')

    def tearDown(self):
        self.context.close()
        self.assertFalse(self.errors)

    def enter_app(self):
        self.intro.locator('[data-answer=yes]').click()
        self.intro.locator('.enter').click()
        self.page.locator('#friendshipIntro').wait_for(state='detached')

    def test_wrong_correct_and_keyboard_handoff(self):
        self.assertTrue(self.page.locator('#studyApp').evaluate('(el) => el.hidden && el.inert'))
        self.assertFalse(self.page.locator('#mainContentArea').is_visible())
        self.page.evaluate("window.postMessage({type:'tadr:intro-complete'}, location.origin)")
        self.intro.locator('.enter').evaluate('(el) => el.click()')
        self.assertTrue(self.page.locator('#studyApp').evaluate('(el) => el.hidden'))
        self.intro.locator('[data-answer=no]').click()
        self.assertTrue(self.intro.locator('#question-panel').is_visible())
        self.assertIn('chắc chưa', self.intro.locator('#feedback').inner_text())
        self.assertFalse(self.intro.locator('.enter').is_visible())
        self.intro.locator('[data-answer=yes]').focus()
        self.page.keyboard.press('Enter')
        self.assertTrue(self.intro.locator('#success-panel').is_visible())
        self.assertEqual(self.intro.locator('#replay').count(), 0)
        self.assertTrue(self.page.locator('#studyApp').evaluate('(el) => el.hidden'))
        self.intro.locator('.enter').click()
        self.page.locator('#friendshipIntro').wait_for(state='detached')
        self.assertTrue(self.page.locator('#studyApp').evaluate('(el) => !el.hidden && !el.inert'))
        self.assertTrue(self.page.locator('#mainContentArea').is_visible())
        self.assertTrue(self.page.locator('#mainContentArea').evaluate('(el) => el === document.activeElement'))
        self.assertFalse(self.page.locator('body').evaluate("(el) => el.classList.contains('intro-pending')"))
        self.page.locator('#nav-listening_mock').click()
        self.assertTrue(self.page.locator('#view-listening_mock').is_visible())

    def test_reload_reopens_intro_without_changing_saved_answers(self):
        self.page.evaluate("localStorage.setItem('b1_signs_answers', '{\"0_0\":\"A\"}')")
        self.page.reload(wait_until='networkidle')
        self.assertTrue(self.page.locator('#studyApp').evaluate('(el) => el.hidden'))
        self.enter_app()
        self.assertEqual(self.page.evaluate("localStorage.getItem('b1_signs_answers')"), '{"0_0":"A"}')
        self.page.reload(wait_until='networkidle')
        self.assertTrue(self.page.locator('#friendshipIntro').is_visible())
        self.assertTrue(self.page.locator('#studyApp').evaluate('(el) => el.hidden && el.inert'))
        self.assertEqual(self.page.evaluate("localStorage.getItem('b1_signs_answers')"), '{"0_0":"A"}')

    def test_mobile_keeps_approved_design_and_opens_app(self):
        self.page.set_viewport_size({'width': 390, 'height': 844})
        self.assertFalse(self.intro.locator('.friend-name').first.is_visible())
        self.assertEqual(self.intro.locator('.avatar').count(), 2)
        self.assertEqual(self.intro.locator('.question br').count(), 0)
        self.assertEqual(self.intro.get_by_text('BẢN DEMO').count(), 0)
        self.assertEqual(self.intro.locator('.card-foot').evaluate('(el) => getComputedStyle(el).fontSize'), '11px')
        self.assertEqual(self.page.locator('#friendshipIntro').bounding_box()['width'], 390)
        self.assertTrue(self.page.evaluate('document.documentElement.scrollWidth <= innerWidth'))
        self.enter_app()
        self.assertLess(self.page.locator('#mainContentArea').bounding_box()['x'], 50)
        self.assertTrue(self.page.evaluate('document.documentElement.scrollWidth <= innerWidth'))

    def test_persistent_no_unlocks_between_15_and_20_clicks(self):
        no_btn = self.intro.locator('[data-answer=no]')
        clicks = 0
        for _ in range(14):
            no_btn.click()
            clicks += 1
            self.assertTrue(self.intro.locator('#question-panel').is_visible())
            self.assertFalse(self.intro.locator('#success-panel').is_visible())
        while self.intro.locator('#question-panel').is_visible() and clicks < 20:
            no_btn.click()
            clicks += 1
        self.assertGreaterEqual(clicks, 15)
        self.assertLessEqual(clicks, 20)
        self.assertTrue(self.intro.locator('#success-panel').is_visible())
        self.assertEqual(self.intro.locator('#success-title').inner_text(), 'Tình bạn này trong sáng như gương')
        self.intro.locator('.enter').click()
        self.page.locator('#friendshipIntro').wait_for(state='detached')
        self.assertTrue(self.page.locator('#studyApp').evaluate('(el) => !el.hidden && !el.inert'))


if __name__ == '__main__':
    unittest.main()
