
from fastapi import FastAPI

from backend.app.routers import releases

app = FastAPI(
    title="ReleaseGuard API",
    description="Release validation and safety platform",
    version="0.1.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to ReleaseGuard"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


app.include_router(releases.router)
