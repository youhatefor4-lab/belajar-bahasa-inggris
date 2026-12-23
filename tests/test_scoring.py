import unittest

from quiz_data import EXERCISES
from scoring import is_correct


class ScoringTests(unittest.TestCase):
    def test_accepts_case_and_spacing_variants(self):
        self.assertTrue(is_correct("  HAS   WORKED. ", EXERCISES[0]["accepted_answers"]))

    def test_accepts_alternate_grammatical_answer(self):
        self.assertTrue(is_correct("has been working", EXERCISES[0]["accepted_answers"]))

    def test_rejects_wrong_and_empty_answers(self):
        accepted = EXERCISES[0]["accepted_answers"]
        self.assertFalse(is_correct("have work", accepted))
        self.assertFalse(is_correct("  ", accepted))

    def test_exercise_bank_has_ten_questions(self):
        self.assertEqual(len(EXERCISES), 10)


if __name__ == "__main__":
    unittest.main()
