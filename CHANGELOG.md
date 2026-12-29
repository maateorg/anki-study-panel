# Changelog

## Unreleased

- New: predicted recall on exam day, from FSRS, with the weakest topic.
- New: estimated review load until each exam, with a warning on peaks.
- New: weekly rest days.
- New: export exams to a calendar (`.ics`).
- New: optional-deck suffixes and grouped subdecks can be configured.
- Automated tests, linting and packaging in CI.
- File names, code comments and documentation in English.
- Fixed: "Review mistakes" could pick cards from other decks when the name had `_` or `*`.
- Fixed: exams now follow their deck when it is renamed.
- Fixed: 29 February can be used as a rest day.
- Fixed: "Review mistakes" no longer collides with a normal deck of the same name.
- Faster streak and activity map on long histories.
- More general study advice on the deck screen.
- Tests for the dialogs, using Anki's real interface.

## 1.0 - 2026-12-29

First release: exam countdowns, today's summary, deck metrics, mistake review, Pomodoro, activity heatmap, share card, customization and five languages.
