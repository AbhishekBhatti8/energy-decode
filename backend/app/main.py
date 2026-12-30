from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.engines.numerology import numerology_profile

app = FastAPI(
    title="Energy Decode API",
    version="0.2.0",
)


class NumerologyPreviewRequest(BaseModel):
    full_name: str = Field(min_length=1, max_length=120)
    date_of_birth: str = Field(pattern=r"^\\d{4}-\\d{2}-\\d{2}$")
    house_number: str | None = Field(default=None, max_length=30)
    mobile_number: str | None = Field(default=None, max_length=20)
    forecast_year: int | None = Field(default=None, ge=1900, le=2200)


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "energy-decode-api",
    }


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
