import json
import unittest

from update_reports import BEGIN, END, refresh


class ReportTests(unittest.TestCase):
    def setUp(self):
        self.original = f'Intro\n{BEGIN}\n{END}\nProjects\n'
        self.rows = [{'date': f'2026-11-{d:02d}', 'projects': [{'name': f'Tool {d}'}]}
                     for d in [19, 1, 21, 3]]

    def read(self, path):
        if path == 'reports.js':
            return 'window.REPORTS = ' + json.dumps(self.rows) + ';\n'
        return '# High Star News — ' + path

    def test_order_boundaries_and_repeat(self):
        page = refresh(self.original, self.read)
        self.assertTrue(page.startswith('Intro\n' + BEGIN))
        self.assertTrue(page.endswith(END + '\nProjects\n'))
        self.assertEqual(page.count('/reports/'), 3)
        self.assertLess(page.index('Tool 21'), page.index('Tool 19'))
        self.assertNotIn('Tool 1\n', page)
        self.assertEqual(refresh(page, self.read), page)

    def test_new_edition(self):
        page = refresh(self.original, self.read)
        self.rows.append({'date': '2026-11-25', 'projects': [{'name': 'Tool 25'}]})
        changed = refresh(page, self.read)
        self.assertIn('Tool 25', changed)
        self.assertNotIn('Tool 3', changed)
        self.rows.pop()
        with self.assertRaises(ValueError):
            refresh(changed, self.read)

    def test_missing_article(self):
        with self.assertRaises(OSError):
            refresh(self.original, lambda p: self.read(p) if p.endswith('js') else self.fail_read())

    def fail_read(self):
        raise OSError('article unavailable')

    def test_malformed_feed_or_markers(self):
        for page in ['', self.original + BEGIN, self.original + END, END + BEGIN]:
            with self.assertRaises(ValueError):
                refresh(page, self.read)
        with self.assertRaises(ValueError):
            refresh(self.original, lambda _: 'alert(0)')
        with self.assertRaises(ValueError):
            refresh(self.original, lambda p: self.read(p) if p.endswith('js') else '<html>404</html>')

    def test_untrusted_labels(self):
        self.rows[2]['projects'] = [{'name': 'x](https://invalid)', 'repo': 'org/test-only'}]
        page = refresh(self.original, self.read)
        self.assertNotIn('invalid', page)
        self.assertIn('test-only', page)

    def test_partial_data(self):
        self.rows = self.rows[:2]
        with self.assertRaises(ValueError):
            refresh(self.original, self.read)

