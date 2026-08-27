# Usage Guide

Pulse is a single-user running habit tracker. No accounts, no sign-up — just open it and go.

## Dashboard (`/`)

The home screen shows four things at a glance:

- **Today's status** — whether you've checked in yet, and your distance if you have.
- **Current streak** — how many consecutive days you've logged a run.
- **Best streak** — your all-time longest run of consecutive days.
- **Weekly progress** — a bar showing how close you are to your weekly distance goal.
- **Recent runs** — your last 7 check-ins with date, distance, duration, and pace.

## Logging a Run (`/checkin`)

Tap the **+ Check In** button in the bottom nav to open the form.

1. **Date** — defaults to today. You can log past runs, but not future dates.
2. **Distance** — how far you ran, in kilometres (e.g. `5.0`).
3. **Duration** — how long it took, in minutes (e.g. `30`).
4. **Notes** — optional: how you felt, the route, weather, etc.

Click **Save Check-In** and you'll be redirected to the dashboard with a confirmation.

**Rules:**
- You can only have one check-in per date. Duplicates are rejected with a clear message.
- Distance and duration must be positive numbers.
- The date cannot be in the future.

## History (`/history`)

A full log of every check-in, sorted newest-first. Each row shows:

| Column | Example |
|---|---|
| Date | 15 Mar |
| Distance | 8.0 km |
| Duration | 45 min |
| Pace | 5.6 min/km |
| Notes | "Felt strong today…" |

Two streak badges at the top show your current and all-time best streaks.

## Settings (`/settings`)

### Weekly Goal

Set a target distance in kilometres. The dashboard progress bar fills up as you log runs during the current week (Monday–Sunday). Set to `0` to disable goal tracking.

### Appearance

Toggle between **Light** and **Dark** mode. Your preference is saved automatically and persists across browser sessions.

## Theme Toggle

The sun/moon icon in the top-right corner of the header switches between light and dark mode instantly. It's also available from the Settings page.

## Keyboard Navigation

- **Tab** — move between interactive elements.
- **Enter / Space** — activate buttons and links.
- **Escape** — no special behaviour; standard browser handling.
- A **skip link** ("Skip to main content") appears on focus at the top of every page.

## Tips

- Check in every day to build your streak — the dashboard shows your current 🔥 count.
- Set a realistic weekly goal and watch the progress bar fill up.
- Use the notes field to track how you felt — patterns emerge over weeks.
- The app works offline once loaded; no external services are called.
