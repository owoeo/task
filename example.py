from src.cli import select_window_cli
from src.automator import Automator
import time

def main():
    """
    A comprehensive example demonstrating the library's features.
    """
    # 1. Prompt the user to select a window to attach to.
    # This function is defined in src/cli.py
    window_title = select_window_cli()
    if not window_title:
        print("No window selected. Exiting.")
        return

    try:
        # 2. Initialize the Automator with the selected window title.
        # This will find the window and prepare it for automation.
        automator = Automator(window_title=window_title)

        # 3. Enable the debug overlay.
        # This will open a new window that shows the captured screen
        # and visualizes the automation process.
        automator.enable_debug_overlay()
        print("Debug overlay enabled. A window should appear showing the captured screen.")
        time.sleep(2)

        # 4. Define Regions of Interest (ROIs).
        # ROIs are specific areas of the window that you want to focus on.
        print("Defining ROIs...")
        # Replace these with coordinates relevant to your target application.
        # You can find these coordinates using a screen ruler tool.
        automator.add_roi("status_text", 10, 10, 200, 40)
        automator.add_roi("action_button", 50, 60, 100, 30)
        print("ROIs defined and should be visible on the overlay.")
        time.sleep(2)

        # 5. Perform OCR on an ROI.
        # This will extract text from the specified ROI.
        print("Performing OCR on 'status_text' ROI...")
        status = automator.ocr_roi("status_text")
        print(f"OCR Result: {status}")
        time.sleep(2)

        # 6. Find an image on the screen.
        # This requires an image file named 'target_image.png' to be present
        # in the same directory as the script.
        print("Searching for 'target_image.png' on the screen...")
        image_location = automator.find_image_on_screen("target_image.png")
        if image_location:
            print(f"Image found at: {image_location}")
        else:
            print("Image not found.")
        time.sleep(2)

        # 7. Perform a click action on an ROI.
        # This will simulate a mouse click in the center of the specified ROI.
        print("Clicking on the 'action_button' ROI.")
        automator.click(roi_name="action_button")
        print("Click action performed.")
        time.sleep(2)

    except ValueError as e:
        print(f"An error occurred: {e}")
    except KeyboardInterrupt:
        print("\nAutomation stopped by user.")
    finally:
        # Disable the overlay when the script is done.
        if 'automator' in locals() and automator.debug_overlay_enabled:
            print("Disabling debug overlay.")
            automator.disable_debug_overlay()

if __name__ == "__main__":
    main()