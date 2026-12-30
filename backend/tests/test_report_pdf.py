import unittest

from app.engines.personalised_report import build_personalised_report
from app.engines.report_pdf import render_personalised_report_pdf


class ReportPdfTests(unittest.TestCase):
    def test_pdf_is_generated_in_memory(self):
        payload = build_personalised_report(
            "Sample Customer", "1989-08-08",
            mobile_number="9876543210", forecast_start_year=2027,
        )
        pdf = render_personalised_report_pdf(payload)
        self.assertTrue(pdf.startswith(b"%PDF-"))
        self.assertGreater(len(pdf), 2500)
        self.assertIn(b"%PDF-", pdf[:10])

    def test_pdf_requires_ten_year_forecast(self):
        payload = build_personalised_report(
            "Sample Customer", "1989-08-08", forecast_start_year=2027,
        )
        payload["ten_year_forecast"]["years"] = []
        with self.assertRaises(ValueError):
            render_personalised_report_pdf(payload)

    def test_pdf_requires_customer_details(self):
        payload = build_personalised_report(
            "Sample Customer", "1989-08-08", forecast_start_year=2027,
        )
        payload["personal_details"]["full_name"] = ""
        with self.assertRaises(ValueError):
            render_personalised_report_pdf(payload)


if __name__ == "__main__":
    unittest.main()
