"""What to expect on exam day: predicted recall (FSRS) and review load until then."""
import json
from datetime import timedelta

DID = "(case when odid then odid else did end)"
RETIRED = 0.9  # FSRS defines stability as the days it takes recall to fall to 90 %


def retrievability(stability, decay, days):
    """FSRS forgetting curve: probability of recalling a card `days` after its last review."""
    factor = RETIRED ** (-1 / decay) - 1
    return (1 + factor * max(0, days) / stability) ** -decay


def predicted_recall(col, decks, when_ms):
    """(average recall at `when_ms` if there are no more reviews, cards it is based on).

    Returns (None, 0) without FSRS data, which Anki only stores when FSRS is enabled.
    """
    total, n = 0.0, 0
    for (data,) in col.db.all("select data from cards where queue!=-1 and type!=0 and %s in %s" % (DID, decks)):
        card = json.loads(data or "{}")
        if card.get("s") and card.get("lrt"):
            total += retrievability(card["s"], card.get("decay", 0.5), (when_ms / 1000 - card["lrt"]) / 86400)
            n += 1
    return (round(100 * total / n) if n else None), n


def daily_load(col, decks, study_days, today, exam, new_per_day):
    """Estimated answers per day from today until the day before the exam.

    Assumes every answer is correct, so each interval grows by the card's ease. New cards are
    seen twice on their first day and come back the next day.
    """
    length = max(1, (exam - today).days)
    load = [0] * length

    def schedule(day, interval, ease, times=1):
        while day < length:
            load[day] += times
            interval = max(1, round(interval * ease))
            day += interval

    for due, ivl, factor in col.db.all(
            "select case when odid then odue else due end, ivl, factor from cards where type=2 and queue!=-1 and %s in %s" % (DID, decks)):
        schedule(max(0, due - col.sched.today), max(1, ivl), (factor or 2500) / 1000)
    left = col.db.scalar("select count() from cards where type=0 and queue!=-1 and %s in %s" % (DID, decks))
    for day in study_days:
        offset = (day - today).days
        batch = min(new_per_day, left)
        if not batch or offset >= length:
            continue
        left -= batch
        load[offset] += 2 * batch
        schedule(offset + 1, 1, 2.5, batch)
    return [(today + timedelta(i), n) for i, n in enumerate(load)]
