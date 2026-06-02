from pydantic import BaseModel, Field


class LifeOSEntry(BaseModel):
    id: str
    title: str
    content: str = ""
    status: str = "empty"


class LifeOSSection(BaseModel):
    id: str
    title: str
    entries: list[LifeOSEntry] = Field(default_factory=list)
