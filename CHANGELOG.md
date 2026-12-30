# Changelog

## Unreleased

## 1.3 - 2026-12-30

- Simpler deck screen: one card with today's time, unseen and seen cards, finish date and review success; weak spots and the next seven days below, with nothing to unfold.
- No more «More detail» folds: exam details are always in sight.
- Fewer figures in the exam details and under the activity heatmap.
- Statistics, deck options, editor and dialogs share the panel's surfaces and accent color.
- The review load is now simulated with FSRS: lapses, new intervals and cards being learnt are counted.

## 1.2 - 2026-12-29

- Simpler main screen: today's work per exam, with details and statistics folded away.
- Shorter exam details: only the figures not already on the card.

## 1.1 - 2026-12-29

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
- Fixed: topics are sorted by number (2 before 10).
- Fixed: removing the custom title restores the window title.
- Fixed: card content can no longer trigger panel actions.
- Fixed: the Pomodoro count resets when Anki's day does.

## 1.0 - 2026-12-29

First release: exam countdowns, today's summary, deck metrics, mistake review, Pomodoro, activity heatmap, share card, customization and five languages.
