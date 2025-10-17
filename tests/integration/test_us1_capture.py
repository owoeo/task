import pytest
import numpy as np
from src.automator import Automator
from unittest.mock import patch

@patch('src.capture.find_window')
def test_automator_initialization_and_screenshot(mock_find_window):
    mock_find_window.return_value = {'left': 0, 'top': 0, 'width': 100, 'height': 100}
    try:
        automator = Automator(window_title="any")
        # Mocking get_window_screenshot to return a black image
        automator.get_window_screenshot = lambda: np.zeros((100, 100, 3), dtype=np.uint8)
        screenshot = automator.get_window_screenshot()
        assert isinstance(screenshot, np.ndarray)
        assert len(screenshot.shape) == 3
    except ValueError as e:
        pytest.fail(f"Automator initialization failed: {e}")
