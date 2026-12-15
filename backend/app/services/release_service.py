
from uuid import uuid4
from datetime import datetime, timezone

# Temporary in-memory storage
releases = {}


def create_release(release):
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


def get_all_releases():
    return list(releases.values())


# Retrieve a release using its unique ID
def get_release_by_id(release_id):
    return releases.get(release_id)


# Define the valid next states for each release status
VALID_TRANSITIONS = {
    "PENDING": ["VALIDATING"],
    "VALIDATING": ["APPROVED", "REJECTED"],
    "APPROVED": ["DEPLOYED"],
    "REJECTED": [],
    "DEPLOYED": []
}


# Change a release's status only when the transition is valid
def update_release_status(release_id, new_status):
    release = releases.get(release_id)

    if release is None:
        return None

    current_status = release["status"]

    if new_status not in VALID_TRANSITIONS[current_status]:
        return False

    release["status"] = new_status

    return release


