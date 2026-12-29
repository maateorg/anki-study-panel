"""The dialogs, built with Anki's real Qt interface but without a screen."""
import os
from types import SimpleNamespace

import pytest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
aqt = pytest.importorskip("aqt")

from addon import ajustes, compartir, examenes  # noqa: E402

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
    dialog = examenes.ventana(None, ["Biology"])
    dialog.campos["descansos"].setText("")
    dialog.aceptar()
    (exam,) = examenes.cargar()
    assert (exam["mazo"], exam["nombre"], exam["did"]) == ("Biology", "Biology", did)


def test_editing_an_exam_keeps_it_after_a_rename(app, mw):
    did = add_cards(mw.col, "Biology", 2)
    examenes.ventana(None, ["Biology"]).aceptar()
    mw.col.decks.rename(did, "Cells")
    dialog = examenes.ventana(None, ["Cells"], 0)
    assert dialog.campos["mazo"].currentText() == "Cells"
    dialog.aceptar()
    assert examenes.cargar()[0]["mazo"] == "Cells"


def test_settings_dialog_saves_what_it_shows(app, mw):
    dialog = ajustes.ventana(None, mw.col)
    dialog.campos["titulo"].setText("  My study  ")
    dialog.campos["actividad"].setChecked(False)
    dialog.aceptar()
    saved = ajustes.cargar(mw.col)
    assert saved["titulo"] == "My study" and saved["actividad"] is False


def test_share_card_is_drawn(app, mw):
    image = compartir.imagen(compartir.datos(mw.col))
    assert (image.width(), image.height()) == (1200, 675)
