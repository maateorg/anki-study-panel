"""What to expect on exam day: predicted recall (FSRS) and review load until then."""
import json
import random
from datetime import date, timedelta

from .fsrs import DEFAULT, first_review, interval, retrievability, review

DID = "(case when odid then odid else did end)"
BUDGET = 20000  # card simulations per forecast: few cards get many runs, big decks need fewer
MAX_RUNS = 200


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
    """Expected answers per day from today until the day before the exam.

    With FSRS data it is a Monte Carlo simulation: each review fails with the probability given
    by the forgetting curve, and the next interval comes from the card's new memory state.
    Without FSRS every answer is assumed correct and intervals grow by the card's ease.
    """
    length = max(1, (exam - today).days)
    fsrs, plain = _cards(col, decks, today)
    new = col.db.all("select did from cards where type=0 and queue!=-1 and %s in %s order by due" % (DID, decks))
    batches, left = [], [did for (did,) in new]
    for day in study_days:
        offset = (day - today).days
        if offset < length and left and new_per_day:
            batches.append((offset, left[:new_per_day]))
            left = left[new_per_day:]
    load = [0.0] * length
    for due, ivl, ease in plain:
        _by_ease(load, due, ivl, ease)
    if col.get_config("fsrs", False):
        size = len(fsrs) + sum(len(b) for _, b in batches)
        runs = max(1, min(MAX_RUNS, BUDGET // max(1, size)))
        _monte_carlo(load, fsrs, batches, _options(col), runs, random.Random(0))
    else:
        for offset, batch in batches:
            for _ in batch:
                load[offset] += 2
                _by_ease(load, offset + 1, 1, 2.5)
    return [(today + timedelta(i), round(n)) for i, n in enumerate(load)]


def _cards(col, decks, today):
    """Cards already seen: those with an FSRS memory state, and the rest."""
    fsrs, plain = [], []
    enabled = col.get_config("fsrs", False)
    rows = col.db.all("select did, type, case when odid then odue else due end, ivl, factor, data "
                      "from cards where type!=0 and queue!=-1 and %s in %s" % (DID, decks))
    for did, kind, due, ivl, factor, data in rows:
        offset = max(0, due - col.sched.today) if kind == 2 else 0  # cards being learnt are due now
        card = json.loads(data or "{}")
        if enabled and card.get("s") and card.get("lrt"):
            since = (today - date.fromtimestamp(card["lrt"])).days
            fsrs.append((did, offset, -since, card["s"], card.get("d", 5.0)))
        elif kind == 2:
            plain.append((offset, max(1, ivl), (factor or 2500) / 1000))
    return fsrs, plain


def _options(col):
    """Cached FSRS parameters and desired retention of each deck."""
    cache = {}

    def of(did):
        if did not in cache:
            conf = col.decks.config_dict_for_deck_id(did)
            params = conf.get("fsrsParams6") or DEFAULT
            cache[did] = (tuple(params) if len(params) == len(DEFAULT) else DEFAULT, conf.get("desiredRetention", 0.9))
        return cache[did]

    return of


def _by_ease(load, day, ivl, ease):
    while day < len(load):
        load[day] += 1
        ivl = max(1, round(ivl * ease))
        day += ivl


def _monte_carlo(load, cards, batches, options, runs, rng):
    """Add to `load` the average over `runs` simulated futures."""
    share = 1 / runs

    def simulate(w, retention, day, last, stability, difficulty):
        decay = w[20]
        while day < len(load):
            recall = retrievability(stability, decay, day - last)
            failed = rng.random() > recall
            load[day] += share * (2 if failed else 1)  # a lapse is seen again the same day
            stability, difficulty = review(w, stability, difficulty, recall, 1 if failed else 3)
            last, day = day, day + interval(stability, decay, retention)

    for _ in range(runs):
        for did, day, last, stability, difficulty in cards:
            simulate(*options(did), day, last, stability, difficulty)
        for offset, batch in batches:
            for did in batch:
                w, retention = options(did)
                load[offset] += 2 * share
                stability, difficulty = first_review(w, 3)
                simulate(w, retention, offset + interval(stability, w[20], retention), offset, stability, difficulty)
