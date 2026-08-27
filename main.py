"""Pulse — a runners habit tracker built with FastAPI.

Daily check-ins, streak tracking, weekly goals, and a polished UI.
"""

import os
from contextlib import asynccontextmanager
from datetime import date, timedelta
from typing import Optional

from fastapi import FastAPI, Request, Form, Depends, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from starlette.middleware.sessions import SessionMiddleware

from database import engine, Base, get_db
from models import CheckIn, Settings
from seed import seed_database
from utils.streaks import current_streak, longest_streak, weekly_distance

# ---------------------------------------------------------------------------
# App factory
# ---------------------------------------------------------------------------

SESSION_SECRET = os.getenv("SESSION_SECRET", "cenius-dev-a3f7b2c1d4e5f6a7")


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Create tables and seed demo data on startup."""
    Base.metadata.create_all(bind=engine)
    db = next(get_db())
    try:
        if db.query(CheckIn).count() == 0:
            seed_database()
    finally:
        db.close()
    yield


app = FastAPI(
    title="Pulse",
    description="A runner's habit tracker — log runs, track streaks, hit goals.",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(SessionMiddleware, secret_key=SESSION_SECRET)
app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

FLASH_KEY = "_flash_messages"


def flash(request: Request, message: str, category: str = "success") -> None:
    """Queue a flash message for the next request."""
    msgs = request.session.get(FLASH_KEY, [])
    msgs.append({"message": message, "category": category})
    request.session[FLASH_KEY] = msgs


def pop_flash(request: Request) -> list[dict]:
    """Retrieve and clear flash messages."""
    msgs = request.session.pop(FLASH_KEY, [])
    return msgs


def get_settings(db: Session) -> Settings:
    """Return the single Settings row, creating it if missing."""
    s = db.query(Settings).first()
    if s is None:
        s = Settings(weekly_goal_km=0.0, dark_mode=False)
        db.add(s)
        db.commit()
        db.refresh(s)
    return s


def get_all_dates(db: Session) -> list[date]:
    """Return every check-in date, sorted ascending."""
    rows = db.query(CheckIn.date).order_by(CheckIn.date.asc()).all()
    return [r[0] for r in rows]


def get_dates_and_distances(db: Session) -> list[tuple[date, float]]:
    rows = db.query(CheckIn.date, CheckIn.distance_km).order_by(CheckIn.date.asc()).all()
    return [(r[0], r[1]) for r in rows]


# ---------------------------------------------------------------------------
# Dashboard — GET /
# ---------------------------------------------------------------------------


@app.get("/", response_class=HTMLResponse)
def dashboard(request: Request, db: Session = Depends(get_db)):
    settings = get_settings(db)
    today = date.today()

    today_checkin = db.query(CheckIn).filter(CheckIn.date == today).first()

    all_dates = get_all_dates(db)
    streak = current_streak(all_dates)
    best = longest_streak(all_dates)

    week_dist = weekly_distance(get_dates_and_distances(db))
    goal = settings.weekly_goal_km or 0.0
    progress_pct = min(round((week_dist / goal) * 100) if goal > 0 else 0, 100)

    recent = (
        db.query(CheckIn)
        .order_by(CheckIn.date.desc())
        .limit(7)
        .all()
    )

    dark_mode = settings.dark_mode
    flashes = pop_flash(request)

    return templates.TemplateResponse(
        request=request,
        name="dashboard.html",
        context={
            "today": today,
            "today_checkin": today_checkin,
            "streak": streak,
            "longest_streak": best,
            "week_dist": week_dist,
            "goal": goal,
            "progress_pct": progress_pct,
            "recent": recent,
            "dark_mode": dark_mode,
            "flashes": flashes,
        },
    )


# ---------------------------------------------------------------------------
# Check-In — GET /checkin + POST /checkin
# ---------------------------------------------------------------------------


@app.get("/checkin", response_class=HTMLResponse)
def checkin_form(request: Request, db: Session = Depends(get_db)):
    settings = get_settings(db)
    flashes = pop_flash(request)
    today = date.today()
    return templates.TemplateResponse(
        request=request,
        name="checkin.html",
        context={
            "dark_mode": settings.dark_mode,
            "flashes": flashes,
            "errors": {},
            "form_data": {"date": str(today), "distance_km": "", "duration_min": "", "notes": ""},
            "today": today,
        },
    )


@app.post("/checkin", response_class=HTMLResponse)
def checkin_submit(
    request: Request,
    checkin_date: str = Form(...),
    distance_km: str = Form(...),
    duration_min: str = Form(...),
    notes: str = Form(""),
    db: Session = Depends(get_db),
):
    settings = get_settings(db)
    errors: dict[str, str] = {}
    form_data = {
        "date": checkin_date,
        "distance_km": distance_km,
        "duration_min": duration_min,
        "notes": notes,
    }

    # --- date validation ---
    try:
        parsed_date = date.fromisoformat(checkin_date)
    except (ValueError, TypeError):
        errors["date"] = "Enter a valid date (YYYY-MM-DD)."
        parsed_date = None

    if parsed_date is not None and parsed_date > date.today():
        errors["date"] = "Date cannot be in the future."

    # --- distance validation ---
    try:
        dist = float(distance_km)
        if dist <= 0:
            errors["distance_km"] = "Distance must be greater than 0."
    except (ValueError, TypeError):
        errors["distance_km"] = "Enter a valid number."

    # --- duration validation ---
    try:
        dur = int(duration_min)
        if dur <= 0:
            errors["duration_min"] = "Duration must be greater than 0."
    except (ValueError, TypeError):
        errors["duration_min"] = "Enter a whole number of minutes."

    if errors:
        flashes = pop_flash(request)
        return templates.TemplateResponse(
            request=request,
            name="checkin.html",
            context={
                "dark_mode": settings.dark_mode,
                "flashes": flashes,
                "errors": errors,
                "form_data": form_data,
                "today": date.today(),
            },
            status_code=422,
        )

    # --- duplicate check ---
    existing = db.query(CheckIn).filter(CheckIn.date == parsed_date).first()
    if existing:
        flash(request, f"A check-in for {parsed_date} already exists.", "error")
        return RedirectResponse(url="/", status_code=303)

    # --- persist ---
    checkin = CheckIn(
        date=parsed_date,
        distance_km=dist,
        duration_min=dur,
        notes=notes.strip() or None,
    )
    db.add(checkin)
    db.commit()

    flash(request, f"Check-in for {parsed_date} saved! Great run! 🏃", "success")
    return RedirectResponse(url="/", status_code=303)


# ---------------------------------------------------------------------------
# History — GET /history
# ---------------------------------------------------------------------------


@app.get("/history", response_class=HTMLResponse)
def history(request: Request, db: Session = Depends(get_db)):
    settings = get_settings(db)
    all_dates = get_all_dates(db)
    streak = current_streak(all_dates)
    best = longest_streak(all_dates)

    checkins = (
        db.query(CheckIn)
        .order_by(CheckIn.date.desc())
        .all()
    )

    # Compute pace for display
    enriched = []
    for c in checkins:
        pace = round(c.duration_min / c.distance_km, 1) if c.distance_km > 0 else 0
        enriched.append({"checkin": c, "pace": pace})

    flashes = pop_flash(request)

    return templates.TemplateResponse(
        request=request,
        name="history.html",
        context={
            "dark_mode": settings.dark_mode,
            "streak": streak,
            "longest_streak": best,
            "checkins": enriched,
            "total_count": len(checkins),
            "flashes": flashes,
        },
    )


# ---------------------------------------------------------------------------
# Settings — GET /settings + POST /settings
# ---------------------------------------------------------------------------


@app.get("/settings", response_class=HTMLResponse)
def settings_page(request: Request, db: Session = Depends(get_db)):
    settings = get_settings(db)
    flashes = pop_flash(request)
    return templates.TemplateResponse(
        request=request,
        name="settings.html",
        context={
            "dark_mode": settings.dark_mode,
            "weekly_goal": settings.weekly_goal_km,
            "flashes": flashes,
            "error": None,
        },
    )


@app.post("/settings", response_class=HTMLResponse)
def settings_update(
    request: Request,
    weekly_goal_km: str = Form(...),
    db: Session = Depends(get_db),
):
    settings = get_settings(db)
    error = None

    try:
        goal = float(weekly_goal_km)
        if goal < 0:
            error = "Goal must be 0 or greater."
    except (ValueError, TypeError):
        error = "Enter a valid number."

    if error:
        flashes = pop_flash(request)
        return templates.TemplateResponse(
            request=request,
            name="settings.html",
            context={
                "dark_mode": settings.dark_mode,
                "weekly_goal": weekly_goal_km,
                "flashes": flashes,
                "error": error,
            },
            status_code=422,
        )

    settings.weekly_goal_km = goal
    db.commit()
    flash(request, f"Weekly goal updated to {goal} km.", "success")
    return RedirectResponse(url="/settings", status_code=303)


# ---------------------------------------------------------------------------
# Theme toggle — GET /toggle-theme
# ---------------------------------------------------------------------------


@app.get("/toggle-theme")
def toggle_theme(request: Request, db: Session = Depends(get_db)):
    settings = get_settings(db)
    settings.dark_mode = not settings.dark_mode
    db.commit()

    referer = request.headers.get("referer", "/")
    return RedirectResponse(url=referer, status_code=303)


# ---------------------------------------------------------------------------
# Seed endpoint — GET /seed  (public convenience)
# ---------------------------------------------------------------------------


@app.get("/seed")
def seed_endpoint(request: Request):
    seed_database()
    flash(request, "Demo data seeded — 30 days of sample runs.", "success")
    return RedirectResponse(url="/", status_code=303)


# ---------------------------------------------------------------------------
# Health check
# ---------------------------------------------------------------------------


@app.get("/health")
def health():
    return {"status": "ok"}
