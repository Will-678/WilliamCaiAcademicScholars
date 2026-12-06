import unittest
from datetime import datetime, timezone
from tools.report_freshness import assess

class FreshnessTests(unittest.TestCase):
    def test_stale_saved_report(self):
        result = assess(['2026-11-23-090848.md'], datetime(2026,12,6,13,tzinfo=timezone.utc))
        self.assertEqual(result['age_days'],13)
        self.assertFalse(result['current'])

    def test_new_york_date_boundary(self):
        self.assertTrue(assess(['2026-12-05-090000.md'],datetime(2026,12,6,2,tzinfo=timezone.utc))['current'])

    def test_missing_and_future(self):
        now = datetime(2026,12,6,13,tzinfo=timezone.utc)
        self.assertEqual(assess([],now)['issue'],'missing_report')
        self.assertEqual(assess(['2026-12-07-090000.md'],now)['issue'],'future_report')
