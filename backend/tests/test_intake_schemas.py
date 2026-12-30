import unittest
from datetime import date
from pydantic import ValidationError

from app.schemas.intake import (
    AstrologyIntake,
    AstroVastuIntake,
    BirthDetails,
    NumerologyIntake,\n    TarotReadingRequest,
    VastuIntake,
)


BASE = {
    "full_name": "Test Customer",
    "whatsapp_number": "9876543210",
    "privacy_consent": True,
}


class IntakeSchemaTests(unittest.TestCase):
    def test_astrology_accepts_unknown_birth_time(self):
        payload = AstrologyIntake(
            **BASE,
            service="astrology",
            birth_details={
                "date_of_birth": "1990-04-12",
                "birth_time_accuracy": "unknown",
                "birth_city": "Gurugram",
                "birth_country": "India",
            },
        )
        self.assertIsNone(payload.birth_details.birth_time)

    def test_astrology_rejects_time_when_accuracy_unknown(self):
        with self.assertRaises(ValidationError):
            BirthDetails(
                date_of_birth="1990-04-12",
                birth_time="10:30",
                birth_time_accuracy="unknown",
                birth_city="Gurugram",
                birth_country="India",
            )

    def test_vastu_requires_property_details(self):
        payload = VastuIntake(
            **BASE,
            service="vastu",
            property_details={
                "property_type": "flat",
                "property_status": "existing",
                "city": "Gurugram",
                "country": "India",
                "north_degree": 319,
                "floor_plan_available": True,
            },
        )
        self.assertEqual(payload.property_details.north_degree, 319)

    def test_astro_vastu_collects_property_and_birth_details(self):
        payload = AstroVastuIntake(
            **BASE,
            service="astro_vastu",
            property_details={
                "property_type": "home",
                "property_status": "existing",
                "city": "Gurugram",
                "country": "India",
            },
            primary_resident_birth_details={
                "date_of_birth": "1989-08-08",
                "birth_time": "10:20",
                "birth_time_accuracy": "exact",
                "birth_city": "Phagwara",
                "birth_country": "India",
            },
        )
        self.assertEqual(payload.analysis_scope, "individual")
        self.assertEqual(payload.primary_resident_birth_details.date_of_birth, date(1989, 8, 8))

    def test_mobile_analysis_requires_mobile_number(self):
        with self.assertRaises(ValidationError):
            NumerologyIntake(
                **BASE,
                service="numerology",
                product="mobile_analysis",
                date_of_birth="1989-08-08",
            )

    def test_complete_report_requires_name(self):
        with self.assertRaises(ValidationError):
            NumerologyIntake(
                **BASE,
                service="numerology",
                product="complete_report",
                date_of_birth="1989-08-08",
            )

    def test_marketing_consent_is_optional_and_defaults_false(self):
        payload = NumerologyIntake(
            **BASE,
            service="numerology",
            product="mobile_analysis",
            date_of_birth="1989-08-08",
            mobile_number="9876543210",
        )
        self.assertFalse(payload.marketing_consent)

    def test_unknown_fields_are_rejected(self):
        with self.assertRaises(ValidationError):
            VastuIntake(
                **BASE,
                service="vastu",
                unexpected_customer_secret="not-allowed",
                property_details={
                    "property_type": "flat",
                    "property_status": "existing",
                    "city": "Gurugram",
                    "country": "India",
                },
            )

    def test_free_tarot_request_needs_no_customer_contact_details(self):
        payload = TarotReadingRequest(service="tarot", reading_type="three_card", topic="career")
        self.assertEqual(payload.reading_type, "three_card")
        self.assertEqual(payload.topic, "career")

    def test_invalid_tarot_reading_type_is_rejected(self):
        with self.assertRaises(ValidationError):
            TarotReadingRequest(service="tarot", reading_type="five_card")

    def test_invalid_email_is_rejected(self):
        with self.assertRaises(ValidationError):
            AstrologyIntake(
                full_name="Test Customer",
                email="not-an-email",
                privacy_consent=True,
                service="astrology",
                birth_details={
                    "date_of_birth": "1990-04-12",
                    "birth_time_accuracy": "unknown",
                    "birth_city": "Gurugram",
                    "birth_country": "India",
                },
            )


if __name__ == "__main__":
    unittest.main()
