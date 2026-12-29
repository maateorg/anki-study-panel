# Contributing

Bug reports and pull requests are welcome.

## Setup

```bash
pip install -r requirements-dev.txt
ruff check .
pytest
```

To try your changes, run `python scripts/build.py` and install `study-panel.ankiaddon` from **Tools → Add-ons → Install from file**.

## Project layout

| File | Contents |
|---|---|
| `src/__init__.py` | Anki hooks: connects the add-on to the interface |
| `src/panel.py` | Main screen |
| `src/overview.py` | Deck screen and mistake review |
| `src/exams.py` | Exams and rest days |
| `src/fsrs.py` | The FSRS-6 memory model |
| `src/forecast.py` | Predicted recall and review load |
| `src/ics.py` | Calendar export |
| `src/stats.py` | Review history and streaks |
| `src/pomodoro.py` | Pomodoro timer |
| `src/share.py` | Share card |
| `src/settings.py` | Settings |
| `src/style.py` | Styles |
| `src/i18n.py` | Translations |

Function and variable names are still in Spanish; comments and documentation are in English. Keys stored in the collection (such as `panelExamenes`) must not change, or users would lose their data.
