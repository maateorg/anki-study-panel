from datetime import date, timedelta

from addon import overview, panel
from addon.examenes import leer_dias, nombre_mazo
from addon.stats import best_streak, current_streak

from test_panel import add_cards, answer_one

DAY = date(2027, 3, 10)


def test_29_february_is_found_in_the_next_leap_year():
    assert leer_dias("29/2", date(2027, 12, 1), date(2028, 6, 1)) == ["2028-02-29"]


def test_streak_survives_until_the_end_of_today():
    days = {DAY - timedelta(1), DAY - timedelta(2), DAY - timedelta(5)}
    assert current_streak(days, DAY) == 2
    assert current_streak(days, DAY + timedelta(1)) == 0
    assert best_streak(days) == 2


def test_exam_follows_a_renamed_deck(col):
    did = add_cards(col, "Biology", 4)
    exam = {"nombre": "Final", "mazo": "Biology", "did": did,
            "fecha": "2099-01-01", "objetivo": "2098-12-30", "descansos": []}
    col.decks.rename(did, "Cell biology")
    assert nombre_mazo(col, exam) == "Cell biology"
    assert "pe-kpis" in panel.render(col, [exam])


def test_exams_saved_without_a_deck_id_still_work(col):
    assert nombre_mazo(col, {"mazo": "Old"}) == "Old"


def test_deck_search_does_not_treat_underscores_as_wildcards(col):
    add_cards(col, "A_1", 2)
    add_cards(col, "AB1", 3)
    assert len(col.find_cards(overview.buscar_mazo("A_1"))) == 2
    assert len(col.find_cards(overview.buscar_mazo('Say "hi" *'))) == 0


def test_mistake_deck_does_not_reuse_a_normal_deck(col):
    did = add_cards(col, "Biology", 3)
    final = "Refuerzo · Biology"
    add_cards(col, final, 1)
    answer_one(col, did, 1)
    built = overview.refuerzo(col, did)
    assert col.decks.name(built) != final and col.decks.is_filtered(built)


def test_deck_screen_renders(col):
    did = add_cards(col, "Biology", 3)
    answer_one(col, did, 3)
    assert "pe-bars" in overview.render(col, did, 2, 1, 0)
