"""Idempotent seed-data module for Pulse.

Creates 30 days of sample check-ins with realistic running data and a
default Settings row. Safe to re-run: checks for existing data first.
"""

import random
from datetime import date, timedelta
from sqlalchemy.orm import Session

from models import CheckIn, Settings
from database import SessionLocal, engine, Base


def seed_database():
    """Populate the database with demo data. Idempotent."""
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        _seed_settings(db)
        _seed_checkins(db)
        db.commit()
    finally:
        db.close()


def _seed_settings(db: Session):
    existing = db.query(Settings).first()
    if existing is None:
        db.add(Settings(weekly_goal_km=25.0, dark_mode=False))


def _seed_checkins(db: Session):
    existing_count = db.query(CheckIn).count()
    if existing_count > 0:
        return

    today = date.today()
    # Seed 30 days of check-ins with 3-4 intentional gaps for realistic streaks
    gap_days = {2, 8, 15, 22}  # 0-indexed offsets that will be skipped

    checkins = []
    for i in range(30):
        day_offset = 29 - i
        if day_offset in gap_days:
            continue  # intentional rest day

        checkin_date = today - timedelta(days=day_offset)
        # Vary distance and duration to simulate realistic training
        # Mix of: easy runs, tempo runs, long runs
        run_type = random.choices(
            ["easy", "tempo", "long", "recovery"],
            weights=[0.40, 0.25, 0.20, 0.15],
        )[0]

        if run_type == "easy":
            distance = round(random.uniform(4.0, 8.0), 1)
            duration = int(distance * random.uniform(5.5, 6.5))
        elif run_type == "tempo":
            distance = round(random.uniform(5.0, 10.0), 1)
            duration = int(distance * random.uniform(4.5, 5.2))
        elif run_type == "long":
            distance = round(random.uniform(10.0, 21.0), 1)
            duration = int(distance * random.uniform(5.2, 6.2))
        else:  # recovery
            distance = round(random.uniform(2.0, 5.0), 1)
            duration = int(distance * random.uniform(6.5, 7.5))

        notes_options = [
            "Felt strong today, good pace throughout.",
            "Legs were heavy, pushed through it.",
            "Beautiful morning run, saw the sunrise.",
            "Treadmill session — watching the rain outside.",
            "New route through the park, enjoyable change.",
            "Intervals: 4×800m with 2min rest.",
            "Hill repeats today. Tough but rewarding.",
            "Easy recovery jog, kept heart rate low.",
            "Group run with the local club, great energy.",
            "Solo long run, tested new nutrition strategy.",
            "Windy conditions but held pace well.",
            "Felt a bit sluggish, listened to my body.",
            "Trail run — muddy and fun!",
            "Evening run to clear my head after work.",
            "Personal best on the 5k segment!",
            None,
        ]

        notes = random.choice(notes_options)

        checkins.append(
            CheckIn(
                date=checkin_date,
                distance_km=distance,
                duration_min=duration,
                notes=notes,
            )
        )

    db.add_all(checkins)


if __name__ == "__main__":
    seed_database()
    print("Seed complete: demo check-ins and settings created.")
