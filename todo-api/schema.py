from pydantic import BaseModel, ConfigDict, Field
from typing import Optional

class TodoBase(BaseModel):
    title: str = Field(min_length=1, max_length=50)
    content: str = Field(min_length=1, max_length=50)

class TodoCreate(TodoBase):
    pass

class TodoResponse(TodoBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    date: str

class TodoUpdate(TodoBase):
    title: Optional[str] = Field(default=None, min_length=1, max_length=50)
    content: Optional[str] = Field(default=None, min_length=1, max_length=50)