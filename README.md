# Study Panel for Anki

[![Tests](https://github.com/maateorg/anki-study-panel/actions/workflows/tests.yml/badge.svg)](https://github.com/maateorg/anki-study-panel/actions/workflows/tests.yml)

A calm, exam-oriented home screen for Anki: what is left today, how you are doing, and where you are weakest.

![Main screen](screenshots/1-main-screen.png)

## Features

- **Exam countdowns** – pick a deck and a date; the daily number of new cards is worked out for you, with rest days.
- **Today at a glance** – minutes left, time studied, success rate against your 30-day average, streak.
- **Deck screen** – today's plan with time estimate, weak spots, best time of day, 7-day forecast, deck mastery.
- **Review mistakes** – one click builds a filtered deck with the cards you failed in the last 7 days.
- **Pomodoro** in the top bar (Ctrl+Shift+P).
- **Activity heatmap** and progress by topic.
- **Share card** – an image of your progress to paste wherever you like.
- **Customizable** – title, accent color, visible blocks, timers, thresholds.
- **Languages** – English, Spanish, French, German, Portuguese.

| Deck screen | Settings | Share card |
|---|---|---|
| ![](screenshots/2-deck-screen.png) | ![](screenshots/3-settings.png) | ![](screenshots/4-share.png) |

## Install

1. Download `study-panel.ankiaddon` from the Releases page.
2. In Anki: **Tools → Add-ons → Install from file**.
3. Restart Anki.

## Notes

- Desktop only (add-ons do not run on AnkiDroid or AnkiMobile). Tested on Anki 26.09.5 for Windows.
- Exams and settings are stored in your collection, so AnkiWeb syncs them.
- Rest days are typed as day/month (`1/1, 6/1`).
- Add-ons that restyle Anki (themes, other dashboards) may clash; disable them if something looks off.
- Nothing is sent anywhere. The share buttons only open your browser when you click them.

## Development

The logic (daily goal, streak, rest days, Pomodoro, mistake deck) is tested against a real Anki collection, without opening Anki:

```bash
pip install -r requirements-dev.txt
pytest
```

## En español

Panel de estudio para Anki orientado a exámenes: cuenta atrás con objetivo diario, métricas, puntos débiles, pomodoro y diseño personalizable. Se instala con **Herramientas → Complementos → Instalar desde archivo**.

## License

MIT
