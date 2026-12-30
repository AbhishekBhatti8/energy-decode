from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.engines.numerology import numerology_profile
from app.engines.mobile_selection import compare_mobile_numbers

app = FastAPI(
    title="Energy Decode API",
    version="0.2.0",
)


class MobileCompareRequest(BaseModel):
    date_of_birth: str = Field(pattern=r"^\\d{4}-\\d{2}-\\d{2}$")
    mobile_numbers: list[str] = Field(min_length=1, max_length=20)
    goal: str = Field(default="general", max_length=40)


class NumerologyPreviewRequest(BaseModel):
    full_name: str = Field(min_length=1, max_length=120)
    date_of_birth: str = Field(pattern=r"^\d{4}-\d{2}-\d{2}$")
    house_number: str | None = Field(default=None, max_length=30)
    mobile_number: str | None = Field(default=None, max_length=20)
    forecast_year: int | None = Field(default=None, ge=1900, le=2200)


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
