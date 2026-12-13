
from fastapi import APIRouter

from backend.app.schemas.release import ReleaseCreate
from backend.app.services.release_service import (
    create_release,
    get_all_releases
)

router = APIRouter(
    prefix="/api/v1/releases",
    tags=["Releases"]
)


@router.post("/")
def register_release(release: ReleaseCreate):
    return create_release(release)


@router.get("/")
def get_releases():
    return get_all_releases()
