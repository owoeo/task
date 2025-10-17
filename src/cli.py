import argparse
import pygetwindow as gw
from .automator import Automator
from .script import AutomationScript

def select_window_cli():
    """
    Lists all visible windows and asks the user to select one.
    Returns the title of the selected window.
    """
    windows = gw.getAllTitles()
    if not windows:
        print("No windows found.")
        return None

    print("Available windows:")
    for i, title in enumerate(windows):
        if title:
            print(f"  {i}: {title}")

    while True:
        try:
            choice = int(input("Enter the number of the window you want to capture: "))
            if 0 <= choice < len(windows):
                return windows[choice]
            else:
                print("Invalid choice. Please try again.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def main():
    parser = argparse.ArgumentParser(description="Game Automation Core CLI")
    parser.add_argument("script", nargs="?", help="Path to the automation script to run.")
    parser.add_argument("--new-script", help="Create a new script file.")
    parser.add_argument("--record", help="Record a new script.", action="store_true")
    parser.add_argument("--debug", action="store_true", help="Enable the debug overlay.")

    args = parser.parse_args()

    if args.script:
        window_title = select_window_cli()
        if not window_title:
            return

        automator = Automator(window_title=window_title)
        if args.debug:
            automator.enable_debug_overlay()
        script = AutomationScript(automator)
        script.load(args.script)
        script.run()

    elif args.new_script:
        # This part is not fully implemented yet, it's a placeholder
        print(f"Creating a new script at {args.new_script}")
        with open(args.new_script, "w") as f:
            f.write("# New script\n")

    elif args.record:
        # This part is not fully implemented yet, it's a placeholder
        print("Recording a new script... (not implemented)")

    else:
        parser.print_help()

if __name__ == "__main__":
    main()
