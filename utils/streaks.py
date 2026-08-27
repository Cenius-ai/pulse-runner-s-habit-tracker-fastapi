"""Streak calculation utilities.

Pure functions operating on sorted lists of dates. Decoupled from the
database so they are testable and reusable across dashboard and history.
"""

from datetime import date, timedelta


def current_streak(dates: list[date]) -> int:
    """Return the number of consecutive days up to today (or yesterday).

    The streak ends at the latest check-in date if that date is today or
    yesterday; otherwise the streak is broken and returns 0.
    """
    if not dates:
        return 0

    dates_set = set(dates)
    today = date.today()

    if today in dates_set:
        cursor = today
    elif (today - timedelta(days=1)) in dates_set:
        cursor = today - timedelta(days=1)
    else:
        return 0

    streak = 0
    while cursor in dates_set:
        streak += 1
        cursor -= timedelta(days=1)

    return streak


def longest_streak(dates: list[date]) -> int:
    """Return the longest consecutive-day streak across the full history."""
    if not dates:
        return 0

    sorted_dates = sorted(set(dates))
    longest = 1
    current = 1

    for i in range(1, len(sorted_dates)):
        if (sorted_dates[i] - sorted_dates[i - 1]).days == 1:
            current += 1
            if current > longest:
                longest = current
        else:
            current = 1

    return longest


def weekly_distance(dates_and_distances: list[tuple[date, float]]) -> float:
    """Sum distances where the date falls in the current ISO week (Mon-Sun)."""
    today = date.today()
    monday = today - timedelta(days=today.weekday())

    total = 0.0
    for d, dist in dates_and_distances:
        if d >= monday:
            total += dist

    return round(total, 2)
