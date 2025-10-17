# Quickstart: Visual Debug Overlay

This guide shows how to use the Visual Debug Overlay to get real-time feedback on your automation scripts.

## Example

This example builds on the basic automation script and adds the debug overlay.

```python
from game_automator import Automator
import time

# 1. Initialize the Automator
automator = Automator(window_title="My Game")

# 2. Enable the debug overlay
automator.enable_debug_overlay()

# 3. Define ROIs
automator.add_roi("status_text", x=100, y=50, width=200, height=30)
automator.add_roi("action_button", x=150, y=100, width=100, height=40)

# The ROIs will now be visible on the debug overlay window.

# Main automation loop
while True:
    try:
        # 4. Perform OCR
        # The result will be drawn on the overlay automatically
        status = automator.ocr_roi("status_text")

        if "Ready" in status:
            # 5. Perform a click
            # A marker will be drawn at the click location
            automator.click(roi_name="action_button")
            break

        time.sleep(2.0)

    except KeyboardInterrupt:
        break

# 6. Disable the debug overlay when done
automator.disable_debug_overlay()
```
