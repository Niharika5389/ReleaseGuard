
import pytest
from fastapi.testclient import TestClient

from backend.app.main import app
from backend.app.services.release_service import releases

client = TestClient(app)

# Reset release storage before each test
@pytest.fixture(autouse=True)
def clear_releases():
    releases.clear()


# Check whether the health endpoint works
def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


# Check whether a release can be registered successfully
def test_register_release():
    payload = {
        "app_name": "PaymentService",
        "version": "1.0.0",
        "environment": "staging"
    }

    response = client.post("/api/v1/releases/", json=payload)

    assert response.status_code == 200

    data = response.json()

    # Verify the registered release details
    assert data["app_name"] == "PaymentService"
    assert data["version"] == "1.0.0"
    assert data["environment"] == "staging"
    assert data["status"] == "PENDING"

    # Verify automatically generated fields
    assert "release_id" in data
    assert "created_at" in data


# Check whether registered releases can be retrieved
def test_get_releases():
    # Register a release first
    payload = {
        "app_name": "PaymentService",
        "version": "1.0.0",
        "environment": "staging"
    }

    client.post("/api/v1/releases/", json=payload)

    # Request all registered releases
    response = client.get("/api/v1/releases/")

    assert response.status_code == 200

    data = response.json()

    # Verify that the registered release is returned
    assert len(data) == 1
    assert data[0]["app_name"] == "PaymentService"
    assert data[0]["version"] == "1.0.0"



# Check whether the API rejects requests with missing required fields
def test_register_release_missing_version():
    payload = {
        "app_name": "PaymentService",
        "environment": "staging"
    }

    # Attempt to register a release without providing its version
    response = client.post("/api/v1/releases/", json=payload)

    # FastAPI should return 422 for invalid request data
    assert response.status_code == 422



# Check whether the root endpoint returns the welcome message
def test_root():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to ReleaseGuard"
    }



# Check whether an existing release can be retrieved by ID
def test_get_release_by_id():
    payload = {
        "app_name": "PaymentService",
        "version": "1.0.0",
        "environment": "staging"
    }

    # Register a release and capture its generated ID
    create_response = client.post("/api/v1/releases/", json=payload)
    release_id = create_response.json()["release_id"]

    # Retrieve the same release using its ID
    response = client.get(f"/api/v1/releases/{release_id}")

    assert response.status_code == 200
    assert response.json()["release_id"] == release_id
    assert response.json()["app_name"] == "PaymentService"


# Check whether a nonexistent release returns HTTP 404
def test_get_nonexistent_release():
    response = client.get("/api/v1/releases/nonexistent-id")

    assert response.status_code == 404
    assert response.json()["detail"] == "Release not found"



# Check whether a release can move through valid lifecycle states
def test_valid_release_transitions():
    payload = {
        "app_name": "PaymentService",
        "version": "1.0.0",
        "environment": "staging"
    }

    # Register a new release
    create_response = client.post("/api/v1/releases/", json=payload)
    release_id = create_response.json()["release_id"]

    # Move from PENDING to VALIDATING
    response = client.patch(
        f"/api/v1/releases/{release_id}/status",
        json={"new_status": "VALIDATING"}
    )
    assert response.status_code == 200
    assert response.json()["status"] == "VALIDATING"

    # Move from VALIDATING to APPROVED
    response = client.patch(
        f"/api/v1/releases/{release_id}/status",
        json={"new_status": "APPROVED"}
    )
    assert response.status_code == 200
    assert response.json()["status"] == "APPROVED"

    # Move from APPROVED to DEPLOYED
    response = client.patch(
        f"/api/v1/releases/{release_id}/status",
        json={"new_status": "DEPLOYED"}
    )
    assert response.status_code == 200
    assert response.json()["status"] == "DEPLOYED"


# Check whether invalid lifecycle transitions are rejected
def test_invalid_release_transition():
    payload = {
        "app_name": "PaymentService",
        "version": "1.0.0",
        "environment": "staging"
    }

    create_response = client.post("/api/v1/releases/", json=payload)
    release_id = create_response.json()["release_id"]

    # PENDING cannot directly move to DEPLOYED
    response = client.patch(
        f"/api/v1/releases/{release_id}/status",
        json={"new_status": "DEPLOYED"}
    )

    assert response.status_code == 409
    assert response.json()["detail"] == "Invalid release status transition"


# Check whether updating a nonexistent release returns 404
def test_update_nonexistent_release():
    response = client.patch(
        "/api/v1/releases/nonexistent-id/status",
        json={"new_status": "VALIDATING"}
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Release not found"
