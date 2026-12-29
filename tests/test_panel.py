from datetime import date, timedelta

from addon import overview, panel


def add_cards(col, deck, n):
    did = col.decks.id(deck)
    for i in range(n):
        note = col.new_note(col.models.by_name("Basic"))
        note["Front"], note["Back"] = f"question {i}", "answer"
        col.add_note(note, did)
    return did


def exam(deck, days):
    target = date.fromtimestamp(col_today) + timedelta(days)
    return {"nombre": "Final", "mazo": deck, "fecha": target.isoformat(),
            "objetivo": target.isoformat(), "descansos": []}


def answer_one(col, did, ease):
    col.decks.select(did)
    card = col.sched.getCard()
    col.sched.answerCard(card, ease)


def test_empty_collection_renders(col):
    assert 'class="pe"' in panel.render(col, [])


def test_daily_goal_spreads_new_cards_until_the_target_day(col):
    global col_today
    col_today = col.sched.day_cutoff - 86400
    add_cards(col, "Biology", 20)
    html = panel.render(col, [exam("Biology", 3)])
    assert "<b>0/5</b>" in html  # 20 cards over 4 days, today included


def test_studying_counts_towards_the_goal_and_the_streak(col):
    global col_today
    col_today = col.sched.day_cutoff - 86400
    did = add_cards(col, "Biology", 20)
    answer_one(col, did, 3)
    html = panel.render(col, [exam("Biology", 3)])
    assert "<b>1/5</b>" in html


def test_missing_deck_is_reported(col):
    global col_today
    col_today = col.sched.day_cutoff - 86400
    assert "Nope" in panel.render(col, [exam("Nope", 3)])


def test_review_mistakes_deck_is_only_built_after_a_mistake(col):
    did = add_cards(col, "Biology", 3)
    assert overview.refuerzo(col, did) is None
    answer_one(col, did, 1)
    assert col.decks.is_filtered(overview.refuerzo(col, did))
