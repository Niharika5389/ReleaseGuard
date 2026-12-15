
from pydantic import BaseModel, Field

# Validates data received from the client
class ReleaseCreate(BaseModel):
    app_name: str = Field(min_length=1)
    version: str = Field(min_length=1)
    environment: str = Field(min_length=1)

# Defines the structure of data returned by the API
class ReleaseResponse(BaseModel):
    release_id: str
    app_name: str
    version: str
    environment: str
    status: str
    created_at: str


from typing import Literal


# Defines the statuses that a client can request
class ReleaseStatusUpdate(BaseModel):
    new_status: Literal["VALIDATING", "APPROVED", "REJECTED", "DEPLOYED"]

