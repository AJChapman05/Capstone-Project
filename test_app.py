from pathlib import Path
from streamlit.testing.v1 import AppTest


def test_app_displays_decision_and_guarded_review():
    app = AppTest.from_file(str(Path(__file__).resolve().parents[1] / 'app.py'), default_timeout=20).run()
    assert not app.exception
    assert any('BLOCK / DEFER' in element.value for element in app.error)
    assert any('Historical committee review' in element.value for element in app.title)
    assert any('Guarded generative-AI review' in element.value for element in app.subheader)
