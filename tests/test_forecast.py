import json
from datetime import date, timedelta

import pytest
from addon import forecast, ics, panel
from addon.exams import es_descanso

from test_panel import add_cards, answer_one


def test_recall_is_90_percent_after_one_stability():
    assert forecast.retrievability(10, 0.2, 10) == pytest.approx(0.9)
    assert forecast.retrievability(10, 0.2, 0) == 1
    assert forecast.retrievability(10, 0.2, 100) < 0.9


def test_our_curve_matches_the_one_anki_uses(col):
    col.set_config("fsrs", True)
    did = add_cards(col, "Biology", 1)
    answer_one(col, did, 4)
    (cid,) = col.find_cards("")
    data = json.loads(col.db.scalar("select data from cards"))
    days = (col.card_stats_data(cid).fsrs_retrievability, forecast.retrievability(data["s"], data["decay"], 0))
    assert days[0] == pytest.approx(days[1], abs=0.01)


def test_recall_needs_fsrs_data(col):
    add_cards(col, "Biology", 3)
    assert forecast.predicted_recall(col, "(1)", 0) == (None, 0)


def test_load_places_new_cards_and_their_reviews(col):
    did = add_cards(col, "Biology", 4)
    today = date(2027, 1, 1)
    load = forecast.daily_load(col, "(%d)" % did, [today], today, today + timedelta(3), 4)
    assert [n for _, n in load] == [8, 4, 0]


def test_weekly_rest_days():
    exam = {"descansos": [], "semana": [6]}
    assert es_descanso(exam, date(2027, 1, 3))  # Sunday
    assert not es_descanso(exam, date(2027, 1, 4))


def test_calendar_has_an_all_day_event_per_date_and_escapes_text():
    text = ics.calendar([{"nombre": "Maths, part 1", "fecha": "2027-01-20", "objetivo": "2027-01-18"}], "Finish")
    assert text.count("BEGIN:VEVENT") == 2
    assert "DTSTART;VALUE=DATE:20270120\r\nDTEND;VALUE=DATE:20270121" in text
    assert "SUMMARY:Maths\\, part 1" in text


def test_exam_card_shows_the_forecast(col):
    col.set_config("fsrs", True)
    did = add_cards(col, "Biology", 30)
    answer_one(col, did, 4)
    soon = (date.today() + timedelta(10)).isoformat()
    html = panel.render(col, [{"nombre": "Final", "mazo": "Biology", "fecha": soon, "objetivo": soon, "descansos": []}])
    assert "Recuerdo el día del examen" in html or "Recall on exam day" in html
    assert "calendario" in html
