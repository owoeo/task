# Library API Contract - Visual Debug Overlay

This document defines the public API extensions for the Visual Debug Overlay feature.

## `Automator` Class Extensions

```python
class Automator:
    # ... existing methods ...

    # --- Debug Overlay Methods ---

    def enable_debug_overlay(self):
        """
        Enables the debug overlay window.
        """
        pass

    def disable_debug_overlay(self):
        """
        Disables the debug overlay window.
        """
        pass

    def draw_roi_rectangles(self):
        """
        Draws all defined ROIs on the debug overlay.
        """
        pass

    def draw_text(self, text: str, x: int, y: int, color: tuple = (0, 255, 0)):
        """
        Draws text on the debug overlay.
        """
        pass

    def draw_click_marker(self, x: int, y: int, duration: float = 0.5):
        """
        Draws a temporary marker at the given coordinates on the debug overlay.
        """
        pass
```

## Modified Core Methods

The following methods in the `Automator` class will be modified to call the debug overlay methods when the overlay is enabled.

- `ocr_roi()`: Will call `draw_text()` to display the OCR result.
- `find_image_on_screen()`: Will draw a rectangle around the found image.
- `click()`: Will call `draw_click_marker()` to show the click location.
