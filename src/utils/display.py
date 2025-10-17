import cv2
from src.automator import Automator

def display_feed(automator: Automator):
    """
    Displays a live feed from the automator's screenshot captures.
    Press 'q' to quit the feed.
    """
    while True:
        screenshot = automator.get_window_screenshot()
        cv2.imshow("Live Feed", screenshot)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cv2.destroyAllWindows()

if __name__ == '__main__':
    # Example usage:
    # This requires a window with the title "Calculator" to be open.
    # You might need to change this to a window title that exists on your system.
    try:
        # This is an example, you should use the cli to select a window
        # from src.cli import select_window_cli
        # selected_title = select_window_cli()
        selected_title = "Calculator" # Change this to a valid window title
        if selected_title:
            automator = Automator(window_title=selected_title)
            display_feed(automator)
    except ValueError as e:
        print(e)
