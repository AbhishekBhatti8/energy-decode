from datetime import date

import pytest
from pydantic import ValidationError

from app.schemas.intake import (
    AstrologyIntake,
    AstroVastuIntake,
    BirthDetails,
    NumerologyIntake,
    VastuIntake,
    VastuPropertyDetails,
)


BASE = {
    "full_name": "Test Customer",
    "whatsapp_number": "9876543210",
    "privacy_consent": True,
}


def test_astrology_accepts_unknown_birth_time():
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
    assert payload.birth_details.birth_time is None


def test_astrology_rejects_time_when_accuracy_unknown():
    with pytest.raises(ValidationError):
        BirthDetails(
            date_of_birth="1990-04-12",
            birth_time="10:30",
            birth_time_accuracy="unknown",
            birth_city="Gurugram",
            birth_country="India",
        )


def test_vastu_requires_property_details():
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
    assert payload.property_details.north_degree == 319


def test_astro_vastu_collects_property_and_birth_details():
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
    assert payload.analysis_scope == "individual"
    assert payload.primary_resident_birth_details.date_of_birth == date(1989, 8, 8)


def test_mobile_analysis_requires_mobile_number():
    with pytest.raises(ValidationError):
        NumerologyIntake(
            **BASE,
            service="numerology",
            product="mobile_analysis",
            date_of_birth="1989-08-08",
        )


def test_complete_report_requires_name():
    with pytest.raises(ValidationError):
        NumerologyIntake(
            **BASE,
            service="numerology",
            product="complete_report",
            date_of_birth="1989-08-08",
        )


def test_marketing_consent_is_optional_and_defaults_false():
    payload = NumerologyIntake(
        **BASE,
        service="numerology",
        product="mobile_analysis",
        date_of_birth="1989-08-08",
        mobile_number="9876543210",
    )
    assert payload.marketing_consent is False


def test_unknown_fields_are_rejected():
    with pytest.raises(ValidationError):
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
