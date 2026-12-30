"""Validated service-specific intake contracts.

These models validate payloads only. They deliberately do not persist customer data
or accept uploaded file bytes; persistence and authenticated uploads are separate
milestones.
"""
from datetime import date
import re
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, StringConstraints, field_validator, model_validator


NonEmptyText = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
PhoneNumber = Annotated[str, StringConstraints(pattern=r"^[6-9][0-9]{9}$")]
EmailAddress = Annotated[str, StringConstraints(strip_whitespace=True, min_length=5, max_length=254)]


class IntakeBase(BaseModel):
    model_config = ConfigDict(extra="forbid")

    full_name: NonEmptyText = Field(max_length=120)
    email: EmailAddress | None = None
    whatsapp_number: PhoneNumber | None = None
    preferred_language: Literal["English", "Hindi", "Hinglish"] = "Hinglish"
    primary_concern: str | None = Field(default=None, max_length=1500)
    privacy_consent: Literal[True]
    marketing_consent: bool = False

    @field_validator("email")
    @classmethod
    def validate_email_format(cls, value):
        if value is not None and not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", value):
            raise ValueError("Enter a valid email address.")
        return value

    @model_validator(mode="after")
    def require_contact_method(self):
        if not self.email and not self.whatsapp_number:
            raise ValueError("Provide either an email address or a WhatsApp number.")
        return self


class BirthDetails(BaseModel):
    model_config = ConfigDict(extra="forbid")

    date_of_birth: date
    birth_time: str | None = Field(default=None, pattern=r"^(?:[01][0-9]|2[0-3]):[0-5][0-9]$")
    birth_time_accuracy: Literal["exact", "approximate", "unknown"] = "unknown"
    birth_city: NonEmptyText = Field(max_length=100)
    birth_country: NonEmptyText = Field(max_length=100)

    @model_validator(mode="after")
    def validate_birth_time_accuracy(self):
        if self.birth_time_accuracy == "unknown" and self.birth_time is not None:
            raise ValueError("Leave birth_time empty when its accuracy is unknown.")
        if self.birth_time_accuracy in {"exact", "approximate"} and self.birth_time is None:
            raise ValueError("Provide birth_time when accuracy is exact or approximate.")
        return self


class AstrologyIntake(IntakeBase):
    service: Literal["astrology"]
    birth_details: BirthDetails
    consultation_topic: Literal[
        "career", "relationship", "marriage", "family", "education",
        "finance", "general", "other"
    ] = "general"
    specific_questions: str | None = Field(default=None, max_length=2000)


class VastuPropertyDetails(BaseModel):
    model_config = ConfigDict(extra="forbid")

    property_type: Literal["home", "flat", "plot", "office", "shop", "other"]
    property_status: Literal["existing", "under_construction", "planning"]
    city: NonEmptyText = Field(max_length=100)
    country: NonEmptyText = Field(max_length=100)
    plot_or_builtup_dimensions: str | None = Field(default=None, max_length=120)
    floors: int = Field(default=1, ge=1, le=100)
    north_degree: float | None = Field(default=None, ge=0, lt=360)
    floor_plan_available: bool = False
    owned_or_rented: Literal["owned", "rented", "other"] | None = None
    areas_of_concern: str | None = Field(default=None, max_length=1500)


class VastuIntake(IntakeBase):
    service: Literal["vastu"]
    property_details: VastuPropertyDetails


class AstroVastuIntake(IntakeBase):
    service: Literal["astro_vastu"]
    property_details: VastuPropertyDetails
    primary_resident_birth_details: BirthDetails
    additional_resident_birth_details: list[BirthDetails] = Field(default_factory=list, max_length=4)
    analysis_scope: Literal["individual", "family"] = "individual"


class NumerologyIntake(IntakeBase):
    service: Literal["numerology"]
    product: Literal["mobile_analysis", "complete_report"]
    date_of_birth: date
    mobile_number: PhoneNumber | None = None
    house_number: str | None = Field(default=None, max_length=30)
    birth_name: str | None = Field(default=None, max_length=120)
    current_name: str | None = Field(default=None, max_length=120)

    @model_validator(mode="after")
    def validate_product_inputs(self):
        if self.product == "mobile_analysis" and self.mobile_number is None:
            raise ValueError("A mobile number is required for the mobile analysis.")
        if self.product == "complete_report" and not self.birth_name and not self.current_name:
            raise ValueError("Provide a birth name or current name for the complete report.")
        return self



class TarotReadingRequest(BaseModel):
    """Anonymous free Tarot request; no customer contact details are required."""

    model_config = ConfigDict(extra="forbid")

    service: Literal["tarot"]
    reading_type: Literal["daily_card", "one_card", "three_card"] = "one_card"
    topic: Literal[
        "general", "career", "relationship", "finance", "personal_growth", "other"
    ] = "general"
    question: str | None = Field(default=None, max_length=500)
    language: Literal["English", "Hindi", "Hinglish"] = "Hinglish"


IntakePayload = Annotated[
    AstrologyIntake | VastuIntake | AstroVastuIntake | NumerologyIntake,
    Field(discriminator="service"),
]


def validate_intake_payload(payload: IntakePayload) -> dict:
    """Return a non-sensitive validation summary; never echo customer details."""
    return {
        "valid": True,
        "service": payload.service,
        "next_step": "persistence_not_yet_enabled",
        "message": "Your details passed validation. Submission storage is not enabled yet.",
    }
