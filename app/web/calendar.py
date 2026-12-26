from calendar import monthrange
from datetime import date

from fastapi import APIRouter, Depends, Query, Request
from fastapi.responses import HTMLResponse
from sqlmodel import Session, select

from app.db.session import get_session
from app.models import CalendarEvent


router = APIRouter(tags=["pages"])


@router.get("/calendar", response_class=HTMLResponse)
async def calendar(request: Request):
    from app.main import render

    return render(request, "pages/calendar.html", {"title": "Календарь мероприятий"})


@router.get("/calendar/events")
async def calendar_events(
    year: int = Query(ge=1, le=9999),
    month: int = Query(ge=1, le=12),
    session: Session = Depends(get_session),
):
    start_date = date(year, month, 1)
    end_date = date(year, month, monthrange(year, month)[1])
    events = session.exec(
        select(CalendarEvent)
        .where(CalendarEvent.event_date >= start_date, CalendarEvent.event_date <= end_date)
        .order_by(CalendarEvent.event_date, CalendarEvent.title)
    ).all()
    return [
        {
            "id": event.id,
            "date": event.event_date.isoformat(),
            "title": event.title,
            "description": event.description,
        }
        for event in events
    ]
