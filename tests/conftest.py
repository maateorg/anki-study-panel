"""Load the add-on modules without running src/__init__.py, which needs the Anki window."""
import sys
import types
from pathlib import Path

import pytest
from anki.collection import Collection

addon = types.ModuleType("addon")
addon.__path__ = [str(Path(__file__).resolve().parent.parent / "src")]
sys.modules["addon"] = addon


@pytest.fixture
def col(tmp_path):
    collection = Collection(str(tmp_path / "test.anki2"))
    yield collection
    collection.close()
