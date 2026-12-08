"""Browser regression checks: python -m unittest discover -s tests."""
import functools
import http.server
from pathlib import Path
import shutil
import threading
import unittest

from playwright.sync_api import sync_playwright


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *_args):
        pass


class ListeningMockTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root = Path(__file__).resolve().parents[1]
        handler = functools.partial(QuietHandler, directory=str(root))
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
        self.context = self.browser.new_context(viewport={'width': 1366, 'height': 900})
        self.page = self.context.new_page()
        self.errors = []
        self.dialogs = []
        self.page.on('pageerror', lambda error: self.errors.append(str(error)))
        self.page.on('dialog', self.dismiss_dialog)
        self.page.goto(f'http://127.0.0.1:{self.server.server_port}', wait_until='networkidle')
        self.unlock_intro()
        self.page.locator('#nav-listening_mock').click()
        self.page.locator('#listeningMockNewBtn').click()

    def unlock_intro(self):
        intro = self.page.frame_locator('#friendshipIntro')
        intro.locator('[data-answer="yes"]').click()
        intro.locator('.enter').click()
        self.page.locator('#friendshipIntro').wait_for(state='detached')

    def dismiss_dialog(self, dialog):
        self.dialogs.append(dialog.message)
        dialog.dismiss()

    def tearDown(self):
        self.context.close()
        self.assertFalse(self.errors)
        self.assertFalse(self.dialogs)

    def exam(self):
        return self.page.evaluate('state.listeningMock')

    def items(self):
        return self.page.evaluate('getListeningMockItems()')

    def answer(self, question_id, choice):
        self.page.evaluate('([id, choice]) => answerListeningMockQuestion(id, choice)', [question_id, choice])

    def test_structure_sources_and_random_regeneration(self):
        self.assertEqual(self.page.locator('[data-listening-mock-part]').count(), 3)
        self.assertEqual(self.page.locator('[data-listening-mock-question]').count(), 15)
        self.assertEqual(self.page.locator('#view-listening_mock audio').count(), 0)
        original_data = self.page.evaluate('JSON.stringify(APP_DATA.listening_practice)')
        seen = set()
        source_pairs = set()
        self.page.evaluate("""() => {
            let seed = 134;
            Math.random = () => {
                seed = (1664525 * seed + 1013904223) >>> 0;
                return seed / 4294967296;
            };
        }""")
        for _ in range(20):
            previous = self.exam()['questionIds']
            self.page.evaluate('startListeningMock()')
            current = self.exam()['questionIds']
            self.assertEqual(len(set(current)), 15)
            self.assertFalse(set(previous[:5]) & set(current[:5]))
            self.assertNotEqual(previous[5], current[5])
            self.assertNotEqual(previous[10], current[10])
            items = self.items()
            self.assertEqual([item['partData']['part'] for item in items], [1] * 5 + [2] * 5 + [3] * 5)
            source_pairs.add(tuple((items[index]['partData']['ket'], items[index]['partData']['test']) for index in (5, 10)))
            for part in (2, 3):
                block = items[(part - 1) * 5:part * 5]
                source = block[0]['partData']
                self.assertTrue(all((item['partData']['ket'], item['partData']['test']) == (source['ket'], source['test']) for item in block))
                self.assertEqual([item['question']['id'] for item in block], [q['id'] for q in block[0]['partData']['questions']])
            seen.update(item['partData']['id'] for item in items[:5])
            self.assertEqual(self.page.locator('#listeningMockPart2 select option').count(), 45)
        self.assertGreater(len(seen), 1)
        self.assertTrue(any(part2 != part3 for part2, part3 in source_pairs))
        self.assertGreater(len({pair[0] for pair in source_pairs}), 1)
        self.assertGreater(len({pair[1] for pair in source_pairs}), 1)
        self.assertEqual(original_data, self.page.evaluate('JSON.stringify(APP_DATA.listening_practice)'))

    def test_edit_resume_submit_and_lock(self):
        items = self.items()
        first_id = items[0]['question']['id']
        self.page.locator(f'input[name="listening_mock_{first_id}"][value="A"]').check()
        self.page.locator(f'input[name="listening_mock_{first_id}"][value="B"]').check()
        self.assertEqual(self.exam()['answers'][first_id], 'B')
        self.assertEqual(self.page.locator('.listening-mock-feedback').count(), 0)
        self.assertEqual(self.page.locator('#listeningMockResult').count(), 0)
        before = self.exam()
        self.page.evaluate("switchView('listening');switchView('listening_mock')")
        self.assertEqual(before, self.exam())
        self.page.reload(wait_until='networkidle')
        self.unlock_intro()
        self.page.evaluate("switchView('listening_mock')")
        self.assertEqual(before, self.exam())
        for index in (0, 5, 10):
            self.answer(items[index]['question']['id'], items[index]['question']['ans'])
        for index in (1, 6, 11):
            question = items[index]['question']
            wrong = 'A' if question['ans'] != 'A' else 'B'
            self.answer(question['id'], wrong)
        matching = items[7]['question']['id']
        self.page.locator(f'[data-listening-mock-question="{matching}"] select').select_option('A')
        self.page.locator(f'[data-listening-mock-question="{matching}"] select').select_option('')
        self.assertNotIn(matching, self.exam()['answers'])
        self.page.locator('#submitListeningMockBtn').click()
        result = self.page.locator('#listeningMockResult').inner_text()
        self.assertIn('Đúng 3 · Sai 3 · Bỏ trống 9', result)
        self.assertEqual(result.count('1/5'), 3)
        self.assertEqual(self.page.locator('.listening-mock-feedback').count(), 15)
        self.assertEqual(self.page.locator('#view-listening_mock fieldset[disabled]').count(), 15)
        submitted = self.exam()
        self.answer(first_id, 'C')
        self.page.evaluate('submitListeningMock()')
        self.assertEqual(submitted, self.exam())
        self.page.reload(wait_until='networkidle')
        self.unlock_intro()
        self.page.evaluate("switchView('listening_mock')")
        self.assertEqual(submitted, self.exam())
        self.assertIn('Đúng 3 · Sai 3 · Bỏ trống 9', self.page.locator('#listeningMockResult').inner_text())

    def test_score_boundaries_and_practice_isolation(self):
        self.page.evaluate("localStorage.setItem('tadr_listening_practice','{\"keep\":true}');localStorage.setItem('b1_mock_history','[]')")
        for item in self.items():
            self.answer(item['question']['id'], item['question']['ans'])
        self.page.locator('#submitListeningMockBtn').click()
        self.assertIn('Đúng 15 · Sai 0 · Bỏ trống 0', self.page.locator('#listeningMockResult').inner_text())
        self.page.locator('#listeningMockNewBtn').click()
        self.assertEqual(self.exam()['answers'], {})
        self.assertFalse(self.exam()['submitted'])
        self.assertEqual(self.page.locator('.listening-mock-feedback').count(), 0)
        self.page.locator('#submitListeningMockBtn').click()
        self.assertIn('Đúng 0 · Sai 0 · Bỏ trống 15', self.page.locator('#listeningMockResult').inner_text())
        self.assertEqual(self.page.evaluate("localStorage.getItem('tadr_listening_practice')"), '{"keep":true}')
        self.assertEqual(self.page.evaluate("localStorage.getItem('b1_mock_history')"), '[]')

    def test_mobile_navigation_and_listening_reset(self):
        self.page.set_viewport_size({'width': 390, 'height': 844})
        self.page.wait_for_function("document.getElementById('mainContentArea').getBoundingClientRect().left < 50")
        view_bounds = self.page.locator('#view-listening_mock').bounding_box()
        self.assertLessEqual(view_bounds['x'] + view_bounds['width'], 391)
        self.assertEqual(self.page.locator('#mobileNav-listening_mock').count(), 1)
        bounds = self.page.locator('#view-listening_mock').evaluate('(e)=>({width:e.clientWidth,scroll:e.scrollWidth})')
        self.assertLessEqual(bounds['scroll'], bounds['width'] + 1)
        for part in (1, 2, 3):
            self.assertEqual(self.page.locator(f'#listeningMockPart{part} fieldset').count(), 5)
        self.page.evaluate("localStorage.setItem('b1_signs_answers','{\"0_0\":\"A\"}');switchView('listening')")
        self.page.locator('#view-listening button[onclick="resetListeningPractice()"]').click()
        self.assertIsNone(self.exam())
        self.assertIsNone(self.page.evaluate("localStorage.getItem('tadr_listening_mock')"))
        self.assertEqual(self.page.evaluate("localStorage.getItem('b1_signs_answers')"), '{"0_0":"A"}')
        self.page.evaluate("switchView('listening_mock')")
        self.assertEqual(self.page.locator('[data-listening-mock-question]').count(), 0)
        self.assertIn('Sẵn sàng', self.page.locator('#listeningMockContent').inner_text())
        self.page.reload(wait_until='networkidle')
        self.unlock_intro()
        self.assertIsNone(self.exam())


if __name__ == '__main__':
    unittest.main()
