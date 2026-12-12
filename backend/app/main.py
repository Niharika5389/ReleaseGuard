
from fastapi import FastAPI
from pydantic import BaseModel, Field
from uuid import uuid4
from datetime import datetime, timezone

app = FastAPI(
    title="ReleaseGuard API",
    description="Release validation and safety platform",
    version="0.1.0"
)


# Data expected when someone registers a release
class ReleaseCreate(BaseModel):
    app_name: str = Field(min_length=1)
    version: str = Field(min_length=1)
    environment: str = Field(min_length=1)


# Temporary in-memory storage
releases = {}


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


# Register a new release
@app.post("/api/v1/releases")
def register_release(release: ReleaseCreate):

    release_id = str(uuid4())

    new_release = {
        "release_id": release_id,
        "app_name": release.app_name,
        "version": release.version,
        "environment": release.environment,
        "status": "PENDING",
        "created_at": datetime.now(timezone.utc).isoformat()
    }

    releases[release_id] = new_release

    return new_release


# Retrieve all registered releases
@app.get("/api/v1/releases")
def get_releases():
    return list(releases.values())
