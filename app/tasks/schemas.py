from pydantic import BaseModel, ConfigDict

class TaskCreate(BaseModel):
    title: str
    project_id: int

class TaskUpdate(BaseModel):
    title: str | None = None
    is_done: bool | None = None

class TaskRead(BaseModel):
    id: int
    title: str
    is_done: bool
    project_id: int

    model_config = ConfigDict(from_attributes=True)
