import pytest
import cv2
from src.automator import Automator
from unittest.mock import patch

@patch('src.capture.find_window')
def test_ocr_roi(mock_find_window):
    mock_find_window.return_value = {'left': 0, 'top': 0, 'width': 100, 'height': 100}
    
    # This test requires the ocr_test_image.png to be present in the same directory
    image = cv2.imread("/Users/owoeo/Projects/python/task/tests/unit/ocr_test_image.png")
    
    # We need to mock the Automator class to use this image
    class MockAutomator(Automator):
        def get_roi_image(self, name: str):
            return image

    automator = MockAutomator(window_title="any")
    automator.add_roi("test_roi", 0, 0, image.shape[1], image.shape[0])
    
    text = automator.ocr_roi("test_roi")
    
    # The accuracy of OCR can vary, so we check for the presence of the text
    assert "Hello, OCR!" in text
