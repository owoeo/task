import subprocess
import time
import pytest
from src.automator import Automator

@pytest.fixture(scope="module")
def mock_app_process():
    # Start the mock app in a separate process
    process = subprocess.Popen(["python3", "/Users/owoeo/Projects/python/task/tests/integration/mock_app.py"])
    time.sleep(2) # Give it more time to start
    yield process
    process.terminate()

@pytest.mark.skip(reason="This test requires a mock application with a GUI, which is not available in the current test environment.")
def test_click_button_in_mock_app(mock_app_process):
    try:
        automator = Automator(window_title="Mock App")
    except ValueError:
        pytest.fail("Could not find the 'Mock App' window. Make sure it is running.")

    # Hardcoded coordinates for the button in the mock app
    # A more robust test would use image recognition to find the button
    button_x = 100
    button_y = 60

    # Define an ROI for the label
    automator.add_roi("label", 50, 10, 100, 20)

    # Check the initial text
    initial_text = automator.ocr_roi("label")
    assert "Not Clicked" in initial_text

    # Click the button
    automator.click(x=button_x, y=button_y)
    time.sleep(1) # Give it a moment to update

    # Check the text after clicking
    final_text = automator.ocr_roi("label")
    assert "Clicked!" in final_text
