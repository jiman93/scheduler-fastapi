from sqlmodel import SQLModel, Field


class Event(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    name: str
    description: str
    date: str
    status: str
