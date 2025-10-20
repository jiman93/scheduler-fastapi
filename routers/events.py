from fastapi import HTTPException
from sqlmodel import select
from database import SessionDep, app
from models import Event


@app.post("/events/")
def create_event(event: Event, session: SessionDep) -> Event:
    session.add(event)
    session.commit()
    session.refresh(event)
    return event


@app.get("/events/")
def read_events(session: SessionDep, offset: int = 0, limit: int = 10) -> list[Event]:
    events = session.exec(select(Event).offset(offset).limit(limit)).all()
    return events


@app.get("/events/{event_id}")
def read_event(event_id: int, session: SessionDep) -> Event:
    event = session.get(Event, event_id)
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
    return event


@app.delete("/events/{event_id}")
def delete_event(event_id: int, session: SessionDep):
    event = session.get(Event, event_id)
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
    session.delete(event)
    session.commit()
    return {"message": "Event deleted successfully"}


@app.put("/events/{event_id}")
def update_event(event_id: int, event_update: Event, session: SessionDep):
    existing_event = session.get(Event, event_id)
    if existing_event is None:
        raise HTTPException(status_code=404, detail="Event not found")
    existing_event.name = event_update.name
    existing_event.description = event_update.description
    existing_event.date = event_update.date
    existing_event.status = event_update.status
    session.add(existing_event)
    session.commit()
    session.refresh(existing_event)
    return existing_event
