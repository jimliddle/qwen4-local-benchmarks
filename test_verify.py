import copy
import unittest

import verify


class ExportChecks(unittest.TestCase):
    def setUp(self):
        self.records = verify.read('data/responses.json')
        self.cases = verify.read('data/cases.json')
        self.metrics = verify.read('data/metrics.json')
        self.reviews = verify.read('data/reviews.json')

    def check(self):
        return verify.check(self.records, self.cases, self.metrics, self.reviews)

    def test_recorded_results(self):
        result = self.check()
        self.assertEqual([result[a][0] for a in verify.ARMS], [3, 4, 5, 6])
        self.assertEqual([round(result[a][1], 1) for a in verify.ARMS], [14.8, 34.2, 3.3, 5.1])

    def test_changed_answer(self):
        self.records[0]['final'] += ' invented text'
        with self.assertRaises(AssertionError):
            self.check()

    def test_changed_prompt(self):
        self.records[0]['request']['messages'][1]['content'] += ' changed'
        with self.assertRaises(AssertionError):
            self.check()

    def test_changed_time(self):
        self.records[0]['total_elapsed_s'] += 1
        with self.assertRaises(AssertionError):
            self.check()

    def test_changed_review(self):
        self.reviews['qwen38-off']['procurement-17']['substantive_pass'] = True
        with self.assertRaises(AssertionError):
            self.check()

    def test_missing_record(self):
        self.records.pop()
        with self.assertRaises(AssertionError):
            self.check()

    def test_duplicate_record(self):
        self.records[1] = copy.deepcopy(self.records[0])
        with self.assertRaises(AssertionError):
            self.check()


if __name__ == '__main__':
    unittest.main()
