"""Main FastAPI application entry point for SecureFlow."""

from fastapi import FastAPI

app = FastAPI(
    title="SecureFlow",
    description="API security analysis platform for OpenAPI 3.x specifications.",
    version="0.1.0",
)


@app.get("/health", tags=["system"])
async def health_check() -> dict[str, str]:
    """Return service health status."""
    return {"status": "ok"}
