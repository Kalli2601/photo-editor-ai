from pydantic import BaseModel, Field


class EditOptions(BaseModel):
    operation: str = Field(..., description="Operation name")
    intensity: float = Field(1.0, ge=0.0, le=10.0, description="Operation strength")
