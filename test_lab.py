import unittest
from lab import detect

class LoginTests(unittest.TestCase):
    def check_sequence(self, count, end, account="sam"):
        events = [(i,"sam","failure") for i in range(count)]
        events += [(end,account,"success"),(end+1,account,"success")]
        return list(detect(events))

    def test_inclusive_boundary_and_reset(self):
        self.assertEqual(self.check_sequence(5,300), [("sam",300,[0,1,2,3,4])])

    def test_expired(self):
        self.assertEqual(self.check_sequence(5,301), [])

    def test_separate_accounts(self):
        self.assertEqual(self.check_sequence(5,10,"lee"), [])

    def test_below_threshold(self):
        self.assertEqual(self.check_sequence(4,10), [])
