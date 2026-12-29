# Study Panel for Anki

[![Tests](https://github.com/maateorg/anki-study-panel/actions/workflows/tests.yml/badge.svg)](https://github.com/maateorg/anki-study-panel/actions/workflows/tests.yml)
[![Release](https://img.shields.io/github/v/release/maateorg/anki-study-panel)](https://github.com/maateorg/anki-study-panel/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

A calm, exam-oriented home screen for [Anki](https://apps.ankiweb.net). It shows only what you need to do today; details and statistics stay folded until you open them.

![Main screen](screenshots/1-main-screen.png)

## Features

| | |
|---|---|
| **Exam countdowns** | Pick a deck and a date; the daily number of new cards is worked out for you, with rest days. |
| **Exam forecast** | With FSRS enabled, how much you will remember on exam day; and a warning if one day has too many reviews. |
| **Weekly rest and calendar** | Rest on the weekdays you choose and export your exams as `.ics`. |
| **Today at a glance** | Minutes left, time studied, success rate against your 30-day average, streak. |
| **Deck screen** | Today's plan with time estimate, weak spots, best time of day, 7-day forecast, deck mastery. |
| **Review mistakes** | One click builds a filtered deck with the cards you failed in the last 7 days. |
| **Pomodoro** | A timer in the top bar (Ctrl+Shift+P). |
| **Progress** | Activity heatmap, progress by topic and a shareable image. |
| **Customizable** | Title, accent color, visible blocks, timers and thresholds. |
| **Languages** | English, Spanish, French, German and Portuguese. |

| Deck screen | Settings | Share card |
|---|---|---|
| ![Deck screen](screenshots/2-deck-screen.png) | ![Settings](screenshots/3-settings.png) | ![Share card](screenshots/4-share.png) |

## Unfolded

The home screen stays short. Everything else is one click away.

**Exam details** – under *More detail*.

![Exam details](screenshots/5-exam-details.png)

**Statistics and options** – activity, progress by topic and the less used buttons.

![Statistics and options](screenshots/6-statistics.png)

**Deck screen** – performance, mastery, weak spots and the next seven days.

![Deck details](screenshots/7-deck-details.png)

## Install

1. Download `study-panel.ankiaddon` from the [latest release](https://github.com/maateorg/anki-study-panel/releases/latest).
2. In Anki, open **Tools → Add-ons → Install from file**.
3. Restart Anki.

## Compatibility and privacy

- Desktop only: add-ons do not run on AnkiDroid or AnkiMobile. Tested on Anki 26.09.5 for Windows.
- Exams and settings are stored in your collection, so AnkiWeb syncs them.
- Rest days are typed as day/month (`1/1, 6/1`).
- A top-level deck such as `Biology (extra)` next to the exam deck `Biology` counts as optional. The suffixes are configurable.
- The forecast is an estimate: recall assumes no more reviews, and the load assumes every answer is correct.
- Add-ons that restyle Anki (themes, other dashboards) may clash; disable them if something looks off.
- Nothing is sent anywhere. The share buttons only open your browser when you click them.

## Development

The logic (daily goal, streak, rest days, Pomodoro, mistake deck) is tested against a real Anki collection, without opening Anki. See [CONTRIBUTING.md](CONTRIBUTING.md) and the [changelog](CHANGELOG.md).

## License

[MIT](LICENSE)
