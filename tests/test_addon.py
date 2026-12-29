"""Load the whole add-on as Anki does, to catch broken imports and hooks."""
import importlib.util
import os
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
aqt = pytest.importorskip("aqt")


def test_addon_loads_and_draws_the_main_screen(col, monkeypatch):
    from aqt.qt import QApplication, QMainWindow, QMenu

    app = QApplication.instance() or QApplication([])
    window = QMainWindow()
    window.col, window.form = col, SimpleNamespace(menuTools=QMenu())
    monkeypatch.setattr(aqt, "mw", window)
    src = Path(__file__).resolve().parent.parent / "src"
    spec = importlib.util.spec_from_file_location("study_panel", src / "__init__.py", submodule_search_locations=[str(src)])
    addon = importlib.util.module_from_spec(spec)
    monkeypatch.setitem(sys.modules, "study_panel", addon)
    spec.loader.exec_module(addon)

    content = SimpleNamespace(stats="")
    addon._on_render(None, content)
    assert app and 'class="pe"' in content.stats
    assert len(window.form.menuTools.actions()) == 3
