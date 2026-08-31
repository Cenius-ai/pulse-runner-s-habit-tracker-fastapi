# Pulse — Runner's Habit Tracker — FastAPI fitness tracker reference implementation

If you want a self-hosted fitness tracker without the vendor lock-in, **Pulse — Runner's Habit Tracker** is ready to run. Built with FastAPI and Apache-2.0-licensed, Pulse — Runner's Habit Tracker ships complete — one clone, one install command. A single-user web application for a runner to track daily check-ins. [Open Pulse — Runner's Habit Tracker on cenius.ai](https://cenius.ai/marketplace/p/pulse-runner-s-habit-tracker?ref=gh&utm_campaign=pulse-runner-s-habit-tracker-fastapi) to customise it without touching a line of Pulse — Runner's Habit Tracker code.


[![License: Apache 2.0](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE) ![Stack](https://img.shields.io/badge/Stack-FastAPI-3b82f6) [![Built with cenius.ai](https://img.shields.io/badge/Built%20with-cenius.ai-8b5cf6)](https://cenius.ai)

[![Open in cenius.ai](https://img.shields.io/badge/▶%20Open%20%26%20edit%20in-cenius.ai-8b5cf6?style=for-the-badge)](https://cenius.ai/marketplace/p/pulse-runner-s-habit-tracker?ref=gh&utm_campaign=pulse-runner-s-habit-tracker-fastapi)

> **▶ [Open & edit in cenius.ai](https://cenius.ai/marketplace/p/pulse-runner-s-habit-tracker?ref=gh&utm_campaign=pulse-runner-s-habit-tracker-fastapi)** — one click to an editable workspace: describe changes in plain English, get an instant preview, one-click deploy and host. Modifications made on the platform come with full rebrand & relicense rights.

_Local clone? See [Quick start](#quick-start) below. cenius.ai is the zero-setup path._

## Demo

![Pulse — Runner's Habit Tracker demo — fitness tracker built with FastAPI](.github/media/hero.gif)

▶ **[Watch the full demo video](https://cenius.ai/marketplace/p/pulse-runner-s-habit-tracker?ref=gh&utm_campaign=pulse-runner-s-habit-tracker-fastapi)** — the complete walkthrough, playing on the project's cenius.ai page · [MP4 file](.github/media/demo.mp4)

## Screenshots

<img src=".github/media/shot-1.png" width="32%" alt="Pulse — Runner's Habit Tracker fitness tracker screenshot 1"/> <img src=".github/media/shot-2.png" width="32%" alt="Pulse — Runner's Habit Tracker fitness tracker screenshot 2"/> <img src=".github/media/shot-3.png" width="32%" alt="Pulse — Runner's Habit Tracker fitness tracker screenshot 3"/>

## Features

- Daily Check-in
- Dashboard View
- Run History
- Streak Tracking
- Light/Dark Mode
- Seeded Demo Data
- Responsive Layout
- Settings Page

## Architecture

A self-contained FastAPI project (24 files): top-level directories include `static/`, `templates/`, `tests/`, `utils/`. `install.sh` provisions dependencies and seeds demo data so the app starts with something real to explore. Step-by-step setup guide: [`INSTALL.md`](INSTALL.md).

## Quick start

```bash
./install.sh   # installs dependencies + seeds demo data
```

See [`INSTALL.md`](INSTALL.md) for full setup and usage instructions.

## Usage guide

Pulse is a single-user running habit tracker. No accounts, no sign-up — just open it and go.

### Dashboard (`/`)

The home screen shows four things at a glance:

- **Today's status** — whether you've checked in yet, and your distance if you have.
- **Current streak** — how many consecutive days you've logged a run.
- **Best streak** — your all-time longest run of consecutive days.
- **Weekly progress** — a bar showing how close you are to your weekly distance goal.
- **Recent runs** — your last 7 check-ins with date, distance, duration, and pace.

### Logging a Run (`/checkin`)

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

### History (`/history`)

A full log of every check-in, sorted newest-first. Each row shows:

| Column | Example |
|---|---|
| Date | 15 Mar |
| Distance | 8.0 km |
| Duration | 45 min |
| Pace | 5.6 min/km |
| Notes | "Felt strong today…" |

Two streak badges at the top show your current and all-time best streaks.

### Settings (`/settings`)

#### Weekly Goal

_Full guide: [`USAGE.md`](USAGE.md)_

## FAQ

### How do I self-host Pulse — Runner's Habit Tracker?

`git clone` + `./install.sh` gets you a running instance — the install script provisions dependencies and demo data. Full steps live in [`INSTALL.md`](INSTALL.md); nothing external is needed to try it.

### Which technology stack does Pulse — Runner's Habit Tracker use?

Powered by FastAPI. This repo is the real thing — full source, seed data, and all — ready to clone and start up. Highlights include daily Check-in.

### How do I make Pulse — Runner's Habit Tracker my own brand?

Yes — and the easiest way is [remixing it on cenius.ai](https://cenius.ai/marketplace/p/pulse-runner-s-habit-tracker?ref=gh&utm_campaign=pulse-runner-s-habit-tracker-fastapi): modifications made on the platform come with full rebrand and relicense rights over your derivative.

### Can I build a business on Pulse — Runner's Habit Tracker?

The code is under the Apache-2.0 license, which allows commercial use without restriction. You can build, sell, and deploy it freely. Full text: [LICENSE](LICENSE).

### Can I change Pulse — Runner's Habit Tracker without writing code?

Open it on [cenius.ai](https://cenius.ai/marketplace/p/pulse-runner-s-habit-tracker?ref=gh&utm_campaign=pulse-runner-s-habit-tracker-fastapi) and describe the changes you want in plain English — the platform modifies the app and gives you a new, downloadable build.

## License & rebranding

Released under the [Apache License 2.0](LICENSE) (© 2026 Cenius AI) — free for personal and commercial use. The Cenius name/logo are trademarks (see NOTICE).

**Need a customized version?** [Remix this app on cenius.ai](https://cenius.ai/marketplace/p/pulse-runner-s-habit-tracker?ref=gh&utm_campaign=pulse-runner-s-habit-tracker-fastapi) — modifications made on the platform come with **full rebrand & relicense rights** over your derivative.

## Built with cenius.ai

This entire application — code, design, seeded demo data — was generated on **[cenius.ai](https://cenius.ai)** from a plain-English description.

- 🚀 [Build your own app on cenius.ai](https://cenius.ai)
- 🎛️ [Remix Pulse — Runner's Habit Tracker on the marketplace](https://cenius.ai/marketplace/p/pulse-runner-s-habit-tracker?ref=gh&utm_campaign=pulse-runner-s-habit-tracker-fastapi) — open it in a workspace, prompt for changes, and ship your own version.

More open-source apps: [the Cenius-ai catalog](https://github.com/Cenius-ai) · [showcase index](https://github.com/Cenius-ai/showcase)
