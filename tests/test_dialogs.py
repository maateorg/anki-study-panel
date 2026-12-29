"""The dialogs, built with Anki's real Qt interface but without a screen."""
import os
from types import SimpleNamespace

import pytest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
aqt = pytest.importorskip("aqt")

from addon import settings, share, exams  # noqa: E402

from test_panel import add_cards  # noqa: E402


@pytest.fixture(scope="module")
def app():
    from aqt.qt import QApplication
    return QApplication.instance() or QApplication([])


@pytest.fixture
def mw(col, monkeypatch):
    fake = SimpleNamespace(col=col)
    monkeypatch.setattr(aqt, "mw", fake)
    return fake


def test_new_exam_is_saved_with_its_deck_id(app, mw):
    did = add_cards(mw.col, "Biology", 2)
    dialog = exams.ventana(None, ["Biology"])
    dialog.campos["descansos"].setText("")
    dialog.aceptar()
    (exam,) = exams.cargar()
    assert (exam["mazo"], exam["nombre"], exam["did"]) == ("Biology", "Biology", did)


def test_editing_an_exam_keeps_it_after_a_rename(app, mw):
    did = add_cards(mw.col, "Biology", 2)
    exams.ventana(None, ["Biology"]).aceptar()
    mw.col.decks.rename(did, "Cells")
    dialog = exams.ventana(None, ["Cells"], 0)
    assert dialog.campos["mazo"].currentText() == "Cells"
    dialog.aceptar()
    assert exams.cargar()[0]["mazo"] == "Cells"


def test_settings_dialog_saves_what_it_shows(app, mw):
    dialog = settings.ventana(None, mw.col)
    dialog.campos["titulo"].setText("  My study  ")
    dialog.campos["actividad"].setChecked(False)
    dialog.aceptar()
    saved = settings.cargar(mw.col)
    assert saved["titulo"] == "My study" and saved["actividad"] is False


def test_share_card_is_drawn(app, mw):
    image = share.imagen(share.datos(mw.col))
    assert (image.width(), image.height()) == (1200, 675)
