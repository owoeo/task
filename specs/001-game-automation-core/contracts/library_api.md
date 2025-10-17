# Library API Contract

This document defines the public API for the Game Automation Core library.

## Core Classes

### `Automator`

The main class for controlling the automation.

```python
class Automator:
    def __init__(self, window_title: str):
        """
        Initializes the automator and attaches to the specified window.
        """
        pass

    def get_window_screenshot(self) -> 'numpy.ndarray':
        """
        Captures a screenshot of the attached window.
        Returns the image as a NumPy array.
        """
        pass

    def add_roi(self, name: str, x: int, y: int, width: int, height: int):
        """
        Defines a Region of Interest (ROI).
        """
        pass

    def get_roi_image(self, name: str) -> 'numpy.ndarray':
        """
        Gets the image of a specific ROI.
        """
        pass

    def ocr_roi(self, name: str) -> str:
        """
        Performs OCR on a specific ROI and returns the text.
        """
        pass

    def find_image_on_screen(self, image_path: str, confidence: float = 0.9) -> tuple[int, int] | None:
        """
        Finds an image on the screen and returns its coordinates.
        """
        pass

    def click(self, x: int | None = None, y: int | None = None, roi_name: str | None = None, button: str = 'left', randomize: bool = True):
        """
        Simulates a mouse click at the given coordinates.
        If randomize is True, adds slight variation to position and timing.
        """
        pass

    def type_text(self, text: str, interval: float = 0.1):
        """
        Types the given text.
        """
        pass

    def wait(self, duration: float):
        """
        Pauses the execution for a given duration in seconds.
        """
        pass
```

### `AutomationScript`

A class to build and run a sequence of actions.

```python
class AutomationScript:
    def __init__(self, automator: Automator):
        """
        Initializes the script with an Automator instance.
        """
        pass

    def add_action(self, action_type: str, **params):
        """
        Adds an action to the script.
        """
        pass

    def run(self):
        """
        Executes the script.
        """
        pass
```
