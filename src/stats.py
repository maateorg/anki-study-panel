"""Review history shared by the main screen and the share card."""
from datetime import date, datetime, timedelta


def today(col):
    """Current Anki day, which starts at the collection's rollover hour and not at midnight."""
    return date.fromtimestamp(col.sched.day_cutoff - 86400)


def answers_per_day(col):
    """{day: number of answers}. Grouped by the database, so long histories stay fast."""
    offset = datetime.fromtimestamp(col.sched.day_cutoff).hour * 3600
    rows = col.db.all("select date(id/1000 - ?, 'unixepoch', 'localtime'), count() "
                      "from revlog where ease>0 group by 1", offset)
    return {date.fromisoformat(day): n for day, n in rows}


def current_streak(days, day):
    """Consecutive studied days up to `day`. Not having studied yet today does not break it."""
    if day not in days:
        day -= timedelta(1)
    streak = 0
    while day in days:
        streak, day = streak + 1, day - timedelta(1)
    return streak


def best_streak(days):
    best = run = 0
    previous = None
    for day in sorted(days):
        run = run + 1 if previous and (day - previous).days == 1 else 1
        best, previous = max(best, run), day
    return best
