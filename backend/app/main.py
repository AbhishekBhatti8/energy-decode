from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from app.schemas.intake import IntakePayload, TarotReadingRequest, validate_intake_payload
from app.api.google_drive_oauth import router as google_drive_oauth_router

from app.engines.numerology import numerology_profile
from app.engines.mobile_selection import compare_mobile_numbers
from app.engines.personal_year_forecast import personal_year_forecast

app = FastAPI(
    title="Energy Decode API",
    version="0.2.0",
)


app.include_router(google_drive_oauth_router)


class MobileCompareRequest(BaseModel):
    date_of_birth: str = Field(pattern=r"^\d{4}-\d{2}-\d{2}$")
    mobile_numbers: list[str] = Field(min_length=1, max_length=20)
    goal: str = Field(default="general", max_length=40)


class PersonalYearForecastRequest(BaseModel):
    date_of_birth: str = Field(pattern=r"^\d{4}-\d{2}-\d{2}$")
    start_year: int | None = Field(default=None, ge=1900, le=2200)
    years: int = Field(default=10, ge=1, le=10)


class NumerologyPreviewRequest(BaseModel):
    full_name: str = Field(min_length=1, max_length=120)
    date_of_birth: str = Field(pattern=r"^\d{4}-\d{2}-\d{2}$")
    house_number: str | None = Field(default=None, max_length=30)
    mobile_number: str | None = Field(default=None, max_length=20)
    forecast_year: int | None = Field(default=None, ge=1900, le=2200)


@app.post("/api/tarot/reading/validate")
def tarot_reading_validate(payload: TarotReadingRequest):
    """Validate an anonymous free Tarot reading request; drawing is not implemented yet."""
    return {
        "valid": True,
        "service": "tarot",
        "reading_type": payload.reading_type,
        "topic": payload.topic,
        "next_step": "card_draw_not_yet_implemented",
        "message": "Tarot request validated. Card selection and interpretation are not enabled yet.",
    }


@app.post("/api/intake/validate")
def intake_validate(payload: IntakePayload):
    """Validate service intake data without storing or echoing personal details."""
    return validate_intake_payload(payload)


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "energy-decode-api",
    }


@app.post("/api/numerology/mobile-compare")
def mobile_number_compare(payload: MobileCompareRequest):
    """Compare user-supplied mobile candidates; no data is persisted."""
    try:
        return compare_mobile_numbers(payload.mobile_numbers, payload.date_of_birth, payload.goal)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@app.post("/api/numerology/preview")
def numerology_preview(payload: NumerologyPreviewRequest):
    """Return a free deterministic numerology preview; no data is persisted."""
    try:
        return numerology_profile(
            name=payload.full_name,
            dob=payload.date_of_birth,
            house=payload.house_number,
            mobile=payload.mobile_number,
            year=payload.forecast_year,
        )
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc



@app.post("/api/numerology/personal-year-forecast")
def numerology_personal_year_forecast(payload: PersonalYearForecastRequest):
    """Return a deterministic calendar-year Personal Year forecast."""
    try:
        return personal_year_forecast(
            dob=payload.date_of_birth,
            start_year=payload.start_year,
            years=payload.years,
        )
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
