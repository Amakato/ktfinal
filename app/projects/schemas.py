from pydantic import BaseModel, ConfigDict

class ProjectCreate(BaseModel):
    title: str
    description: str | None = None

class ProjectRead(BaseModel):
    id: int
    title: str
    description: str | None = None
    owner_id: int

    model_config = ConfigDict(from_attributes=True)
