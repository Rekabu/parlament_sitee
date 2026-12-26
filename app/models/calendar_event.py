from datetime import date

from sqlmodel import Field, SQLModel


class CalendarEvent(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    event_date: date = Field(index=True)
    title: str
    description: str | None = Field(default=None)
