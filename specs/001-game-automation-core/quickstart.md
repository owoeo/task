# Quickstart

This guide provides a basic example of how to use the Game Automation Core library to perform a simple task.

## Prerequisites

- Python 3.11+
- Tesseract OCR engine installed and in your system's PATH.
- The target game or application window must be open.

## Example: Read and Click

This example demonstrates how to:
1.  Attach to a window.
2.  Define a Region of Interest (ROI).
3.  Perform OCR on the ROI.
4.  Click on a button if the OCR text matches a certain value.

```python
from game_automator import Automator

# 1. Initialize the Automator and attach to the game window
try:
    automator = Automator(window_title="My Game")
except ValueError as e:
    print(e)
    exit()

# 2. Define an ROI for the area where a score or status is displayed
automator.add_roi("status_text", x=100, y=50, width=200, height=30)

# 3. Define an ROI for a button to click
automator.add_roi("action_button", x=150, y=100, width=100, height=40)

# Main automation loop
while True:
    try:
        # 4. Perform OCR on the status text ROI
        status = automator.ocr_roi("status_text")
        print(f"Current status: {status}")

        # 5. Check if the status is what we expect
        if "Ready" in status:
            print("Status is 'Ready', clicking the action button.")
            # Click in the center of the action_button ROI
            automator.click(roi_name="action_button")
            print("Action complete. Exiting.")
            break

        # Wait a moment before checking again
        automator.wait(2.0)

    except KeyboardInterrupt:
        print("Automation stopped by user.")
        break
    except Exception as e:
        print(f"An error occurred: {e}")
        break

```
