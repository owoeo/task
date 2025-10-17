import pytest
import numpy as np
from src.automator import Automator
from unittest.mock import patch

@pytest.fixture
def automator():
    with patch('src.capture.find_window') as mock_find_window:
        mock_find_window.return_value = {'left': 0, 'top': 0, 'width': 100, 'height': 100}
        yield Automator(window_title="any")

def test_add_and_get_roi(automator):
    automator.add_roi("test_roi", 10, 20, 30, 40)
    assert "test_roi" in automator.rois

def test_get_roi_image(automator):
    automator.add_roi("test_roi", 0, 0, 10, 10)
    automator.get_window_screenshot = lambda: np.zeros((100, 100, 3), dtype=np.uint8)
    roi_image = automator.get_roi_image("test_roi")
    assert isinstance(roi_image, np.ndarray)
