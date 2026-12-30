import unittest
from datetime import date
from unittest.mock import patch

from app.engines.personal_year_forecast import personal_year_forecast


class PersonalYearForecastTests(unittest.TestCase):
    def test_returns_ten_consecutive_calendar_years(self):
        result = personal_year_forecast("1987-10-14", start_year=2027)
        self.assertEqual(result["start_year"], 2027)
        self.assertEqual(result["end_year"], 2036)
        self.assertEqual(len(result["years"]), 10)
        self.assertEqual([row["year"] for row in result["years"]],
                         list(range(2027, 2037)))

    def test_personal_year_uses_birth_day_month_and_calendar_year(self):
        result = personal_year_forecast("1987-10-14", start_year=2027, years=1)
        # 1+4 + 1+0 + 2+0+2+7 = 17 -> 8
        self.assertEqual(result["years"][0]["compound_number"], 17)
        self.assertEqual(result["years"][0]["personal_year"], 8)
        self.assertEqual(result["years"][0]["theme"], "Management and material goals")

    def test_default_starts_next_calendar_year(self):
        with patch("app.engines.personal_year_forecast.date") as mocked_date:
            mocked_date.today.return_value = date(2026, 12, 30)
            result = personal_year_forecast("1987-10-14")
        self.assertEqual(result["start_year"], 2027)
        self.assertEqual(result["end_year"], 2036)

    def test_invalid_dob_rejected(self):
        with self.assertRaises(ValueError):
            personal_year_forecast("14-10-1987", start_year=2027)

    def test_forecast_length_is_bounded(self):
        with self.assertRaises(ValueError):
            personal_year_forecast("1987-10-14", start_year=2027, years=11)

    def test_start_year_before_birth_rejected(self):
        with self.assertRaises(ValueError):
            personal_year_forecast("1987-10-14", start_year=1986)


if __name__ == "__main__":
    unittest.main()
