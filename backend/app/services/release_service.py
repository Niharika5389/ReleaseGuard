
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
