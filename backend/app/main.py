from fastapi import FastAPI

app = FastAPI(
    title="Energy Decode API",
    version="0.1.0",
)


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "energy-decode-api",
    }