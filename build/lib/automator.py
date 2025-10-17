import numpy as np
from mss import mss
import cv2
import pytesseract
from pynput.mouse import Button, Controller as MouseController
from pynput.keyboard import Key, Controller as KeyboardController
import time
from . import capture


class Automator:
    def __init__(self, window_title: str):
        """
        Initializes the automator and attaches to the specified window.
        """
        self.window_title = window_title
        self.window_region = capture.find_window(self.window_title)
        if self.window_region is None:
            raise ValueError(f"Window with title '{self.window_title}' not found.")
        self.rois = {}

    def get_window_screenshot(self) -> 'np.ndarray':
        """
        Captures a screenshot of the attached window.
        Returns the image as a NumPy array.
        """
        self.window_region = capture.find_window(self.window_title)
        if self.window_region is None:
            raise ValueError(f"Window with title '{self.window_title}' not found.")
        return capture.capture_window(self.window_region)

    def add_roi(self, name: str, x: int, y: int, width: int, height: int):
        """
        Defines a Region of Interest (ROI).
        """
        self.rois[name] = {"x": x, "y": y, "width": width, "height": height}

    def get_roi_image(self, name: str) -> 'np.ndarray':
        """
        Gets the image of a specific ROI.
        """
        if name not in self.rois:
            raise ValueError(f"ROI '{name}' not found.")
        
        roi = self.rois[name]
        screenshot = self.get_window_screenshot()
        
        x, y, w, h = roi['x'], roi['y'], roi['width'], roi['height']
        
        # Ensure the ROI is within the bounds of the screenshot
        if x < 0 or y < 0 or x + w > screenshot.shape[1] or y + h > screenshot.shape[0]:
            raise ValueError(f"ROI '{name}' is out of bounds.")
            
        return screenshot[y:y+h, x:x+w]

    def ocr_roi(self, name: str) -> str:
        """
        Performs OCR on a specific ROI and returns the text.
        """
        roi_image = self.get_roi_image(name)
        text = pytesseract.image_to_string(roi_image)
        return text.strip()

    def find_image_on_screen(self, image_path: str, confidence: float = 0.9) -> tuple[int, int] | None:
        """
        Finds an image on the screen and returns its coordinates.
        """
        pass

    def click(self, x: int | None = None, y: int | None = None, roi_name: str | None = None, button: str = 'left', randomize: bool = True):
        """
        Simulates a mouse click at the given coordinates or in the center of an ROI.
        If randomize is True, adds slight variation to position and timing.
        """
        mouse = MouseController()

        if roi_name:
            if roi_name not in self.rois:
                raise ValueError(f"ROI '{roi_name}' not found.")
            roi = self.rois[roi_name]
            x = self.window_region['left'] + roi['x'] + roi['width'] // 2
            y = self.window_region['top'] + roi['y'] + roi['height'] // 2
        
        if x is None or y is None:
            raise ValueError("Either x, y coordinates or an roi_name must be provided.")

        if randomize:
            x += np.random.randint(-3, 4)
            y += np.random.randint(-3, 4)
            time.sleep(np.random.uniform(0.1, 0.3))

        mouse.position = (x, y)
        time.sleep(0.1)
        
        click_button = Button.left if button == 'left' else Button.right
        mouse.click(click_button, 1)

    def type_text(self, text: str, interval: float = 0.1):
        """
        Types the given text.
        """
        keyboard = KeyboardController()
        for char in text:
            keyboard.press(char)
            keyboard.release(char)
            time.sleep(interval)

    def wait(self, duration: float):
        """
        Pauses the execution for a given duration in seconds.
        """
        pass
