from datetime import date

import pytest
from addon import overview
from addon.settings import PREDETERMINADOS, cargar, colorear
from addon.exams import leer_dias
from addon.pomodoro import Reloj

TODAY = date(2026, 12, 29)


def test_rest_days_take_the_next_occurrence():
    days = leer_dias("30/12, 1/1", TODAY, date(2027, 1, 15))
    assert days == ["2026-12-30", "2027-01-01"]


def test_rest_days_after_the_exam_are_dropped():
    assert leer_dias("1/1; 20/1", TODAY, date(2027, 1, 15)) == ["2027-01-01"]


@pytest.mark.parametrize("text", ["tomorrow", "31/2", "5"])
def test_rest_days_reject_what_is_not_a_date(text):
    with pytest.raises(ValueError):
        leer_dias(text, TODAY, date(2027, 1, 15))


def test_pomodoro_cycle_has_a_long_break_every_fourth_block():
    now = [0]
    clock = Reloj(lambda: now[0])
    settings = dict(trabajo=25, descanso=5, largo=15)
    breaks = []
    for _ in range(4):
        clock.alternar(settings)
        now[0] += 25 * 60
        assert clock.avanzar(settings) == "trabajo"
        breaks.append(clock.fase)
        now[0] += clock.duracion(settings)
        clock.avanzar(settings)
    assert breaks == ["corto", "corto", "corto", "largo"]


def test_pomodoro_pause_keeps_the_time_left():
    now = [0]
    clock = Reloj(lambda: now[0])
    settings = dict(trabajo=25, descanso=5, largo=15)
    clock.alternar(settings)
    now[0] = 600
    clock.alternar(settings)  # pause
    now[0] = 10_000
    clock.alternar(settings)  # resume
    assert clock.fin - now[0] == 15 * 60


def test_saved_settings_override_the_defaults(col):
    col.set_config("panelAjustes", {"trabajo": 50})
    assert cargar(col) == dict(PREDETERMINADOS, trabajo=50)


def test_accent_colour_replaces_both_blues():
    assert colorear("a:#2f6fdb;b:#5b8def", "#000000") == "a:#000000;b:#000000"


def test_finish_date_counts_today_the_limit_and_rest_days():
    hoy = date(2026, 12, 30)
    assert overview.fecha_fin(52, 35, 35, hoy) == date(2026, 12, 31)
    assert overview.fecha_fin(10, 10, 35, hoy) == hoy
    assert overview.fecha_fin(52, 35, 35, hoy, lambda d: d == date(2026, 12, 31)) == date(2027, 1, 1)
    assert overview.fecha_fin(52, 35, 0, hoy) is None
    assert overview.fecha_fin(52, 0, 10, hoy, lambda d: True) is None
