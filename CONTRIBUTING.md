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
| `src/examenes.py` | Exams and rest days |
| `src/stats.py` | Review history and streaks |
| `src/pomodoro.py` | Pomodoro timer |
| `src/compartir.py` | Share card |
| `src/ajustes.py` | Settings |
| `src/estilo.py` | Styles |
| `src/i18n.py` | Translations |

Module and variable names are in Spanish; comments and documentation are in English. Keys stored in the collection (such as `panelExamenes`) must not change, or users would lose their data.
