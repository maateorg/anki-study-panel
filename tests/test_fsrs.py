import json
from datetime import date, timedelta

import pytest
from addon import forecast, fsrs

from test_panel import add_cards, answer_one


def test_interval_is_the_curve_solved_for_time():
    assert fsrs.interval(10, 0.1542, 0.9) == 10
    days = fsrs.interval(100, 0.1542, 0.8)
    assert fsrs.retrievability(100, 0.1542, days) == pytest.approx(0.8, abs=0.005)


def test_a_lapse_shrinks_stability_and_a_success_grows_it():
    lapse, harder = fsrs.review(fsrs.DEFAULT, 20, 5, 0.9, 1)
    success, _ = fsrs.review(fsrs.DEFAULT, 20, 5, 0.9, 3)
    assert lapse < 20 < success and harder > 5


@pytest.mark.parametrize("grade", [1, 3, 4])
def test_first_answer_matches_anki(col, grade):
    col.set_config("fsrs", True)
    add_cards(col, "Biology", 1)
    answer_one(col, col.decks.id("Biology"), grade)
    card = json.loads(col.db.scalar("select data from cards"))
    stability, difficulty = fsrs.first_review(fsrs.DEFAULT, grade)
    assert stability == pytest.approx(card["s"], rel=0.01)
    assert difficulty == pytest.approx(card["d"], abs=0.01)


@pytest.mark.parametrize("grade", [1, 3])
def test_later_review_matches_anki(col, grade):
    col.set_config("fsrs", True)
    did = add_cards(col, "Biology", 1)
    answer_one(col, did, 4)
    (cid,) = col.find_cards("")
    card = col.get_card(cid)
    # pretend the first review was 20 days ago, then answer again
    card.last_review_time -= 20 * 86400
    card.due = col.sched.today
    col.update_card(card)
    before = json.loads(col.db.scalar("select data from cards"))
    answer_one(col, did, grade)
    after = json.loads(col.db.scalar("select data from cards"))
    recall = fsrs.retrievability(before["s"], before["decay"], 20)
    stability, difficulty = fsrs.review(fsrs.DEFAULT, before["s"], before["d"], recall, grade)
    assert stability == pytest.approx(after["s"], rel=0.02)
    assert difficulty == pytest.approx(after["d"], abs=0.02)


def test_simulated_load_counts_lapses_and_is_repeatable(col):
    col.set_config("fsrs", True)
    did = add_cards(col, "Biology", 40)
    today = date.today()
    args = (col, "(%d)" % did, [today], today, today + timedelta(30), 40)
    load = forecast.daily_load(*args)
    assert load == forecast.daily_load(*args)
    assert load[0][1] == 80
    assert sum(n for _, n in load[1:]) > 40  # every card comes back at least once
