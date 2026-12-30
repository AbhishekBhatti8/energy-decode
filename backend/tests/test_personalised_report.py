import unittest
from app.engines.personalised_report import build_personalised_report


class PersonalisedReportTests(unittest.TestCase):
    def test_report_includes_correct_price_and_ten_year_forecast(self):
        report = build_personalised_report(
            "Abhishek Bhatti", "1989-08-08", forecast_start_year=2027
        )
        self.assertEqual(report["report"]["price_inr"], 999)
        self.assertEqual(report["report"]["product_code"], "NUMEROLOGY_COMPLETE")
        self.assertEqual(len(report["ten_year_forecast"]["years"]), 10)
        self.assertEqual(report["ten_year_forecast"]["start_year"], 2027)
        self.assertIn("executive_summary", report)
        self.assertEqual(len(report["life_area_reflections"]), 5)
        self.assertTrue(report["remedy_plan"]["practices"])
        self.assertTrue(report["remedy_plan"]["crystal_guidance"])
        self.assertEqual(len(report["90_day_action_plan"]), 3)

    def test_report_includes_mobile_analysis_when_single_number_supplied(self):
        report = build_personalised_report(
            "Abhishek Bhatti", "1989-08-08",
            mobile_number="9876543210", forecast_start_year=2027,
        )
        self.assertEqual(report["mobile_analysis"]["mode"], "single_number")
        self.assertEqual(report["mobile_analysis"]["analysis"]["mobile_number"], "9876543210")

    def test_report_includes_candidate_comparison(self):
        report = build_personalised_report(
            "Abhishek Bhatti", "1989-08-08",
            candidate_mobile_numbers=["9876543210", "9876501234"],
            forecast_start_year=2027,
        )
        self.assertEqual(report["mobile_analysis"]["mode"], "candidate_comparison")
        self.assertEqual(len(report["mobile_analysis"]["candidates"]), 2)

    def test_report_can_include_house_number(self):
        report = build_personalised_report(
            "Abhishek Bhatti", "1989-08-08",
            house_number_value="24", forecast_start_year=2027,
        )
        self.assertEqual(report["house_number"]["root_number"], 6)

    def test_report_rejects_both_mobile_input_modes(self):
        with self.assertRaises(ValueError):
            build_personalised_report(
                "Abhishek", "1989-08-08", mobile_number="9876543210",
                candidate_mobile_numbers=["9876543210"], forecast_start_year=2027,
            )

    def test_report_requires_nonblank_name(self):
        with self.assertRaises(ValueError):
            build_personalised_report("  ", "1989-08-08", forecast_start_year=2027)


if __name__ == "__main__":
    unittest.main()
