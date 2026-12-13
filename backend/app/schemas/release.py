from pydantic import BaseModel, Field

class ReleaseCreate(BaseModel):
    app_name: str = Field(min_length=1)
    version: str = Field(min_length=1)
    environment: str = Field(min_length=1)
