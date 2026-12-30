import unittest

from app.engines.mobile_selection import (
    CLASS2_PAIR_YOG, compare_mobile_numbers, select_mobile_total,
)


class MobileSelectionTests(unittest.TestCase):
    def test_class2_case_study_one_prioritises_missing_compatible_five(self):
        result = select_mobile_total("1997-04-18", "overall_balance")
        self.assertEqual(result["birth_number"], 9)
        self.assertEqual(result["destiny_number"], 3)
        self.assertIn(5, result["missing_compatible_candidates"])
        self.assertNotIn(6, result["compatible_candidates"])
        self.assertEqual(result["ranked_candidate_totals"][0], 5)

    def test_class2_case_study_two_uses_goal_when_all_beneficial_present(self):
        result = select_mobile_total("1996-03-25", "love_relationship")
        self.assertEqual(result["selection_mode"], "conceptual_numerology_and_goal")
        self.assertEqual(result["common_lucky_compatible_candidates"], [5, 6])
        self.assertEqual(result["ranked_candidate_totals"][:2], [5, 6])

    def test_class2_and_class3_pair_labels_are_separate(self):
        self.assertEqual(CLASS2_PAIR_YOG["21"], "shubh")
        result = compare_mobile_numbers(["7321452913"], "1992-05-10")
        pair21 = next(p for p in result["candidates"][0]["class2_pair_yogs"]
                      if p["pair"] == "21")
        self.assertEqual(pair21["class2_yog"], "shubh")
        self.assertEqual(pair21["class3_status"], "neutral")

    def test_comparison_returns_pair_drawbacks_and_ranking(self):
        result = compare_mobile_numbers(
            ["1413152551", "7321452913"], "1987-10-14", "general"
        )
        self.assertEqual(len(result["candidates"]), 2)
        self.assertEqual(result["candidates"][0]["suggested_order"], 1)
        self.assertIn("class3_bad_pairs",
                      result["candidates"][1]["drawbacks_to_review"])

    def test_invalid_goal_is_rejected(self):
        with self.assertRaises(ValueError):
            select_mobile_total("1997-04-18", "make_me_rich")

    def test_candidate_limit(self):
        with self.assertRaises(ValueError):
            compare_mobile_numbers(["1234567890"] * 21, "1987-10-14")


if __name__ == "__main__":
    unittest.main()
