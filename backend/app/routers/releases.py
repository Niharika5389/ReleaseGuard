
from fastapi import APIRouter, HTTPException

from backend.app.schemas.release import ReleaseCreate, ReleaseResponse
from backend.app.services.release_service import (
    create_release,
    get_all_releases,
    get_release_by_id
)


from backend.app.schemas.release import (
    ReleaseCreate,
    ReleaseResponse,
    ReleaseStatusUpdate
)

from backend.app.services.release_service import (
    create_release,
    get_all_releases,
    get_release_by_id,
    update_release_status
)

router = APIRouter(
    prefix="/api/v1/releases",
    tags=["Releases"]
)

# Register a release and validate the returned response
@router.post("/", response_model=ReleaseResponse)
def register_release(release: ReleaseCreate):
    return create_release(release)


# Retrieve all releases using the defined response structure
@router.get("/", response_model=list[ReleaseResponse])
def get_releases():
    return get_all_releases()



@router.get("/{release_id}", response_model=ReleaseResponse)
def get_release(release_id: str):
    release = get_release_by_id(release_id)

    # Return 404 if the requested release doesn't exist
    if release is None:
        raise HTTPException(
            status_code=404,
            detail="Release not found"
        )

    return release


# Update a release's status through the API
@router.patch("/{release_id}/status", response_model=ReleaseResponse)
def change_release_status(release_id: str, update: ReleaseStatusUpdate):

    result = update_release_status(release_id, update.new_status)

    # Return 404 if the release ID doesn't exist
    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Release not found"
        )

    # Return 409 if the requested transition isn't allowed
    if result is False:
        raise HTTPException(
            status_code=409,
            detail="Invalid release status transition"
        )

    return result
