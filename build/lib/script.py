import toml
from .automator import Automator

class AutomationScript:
    def __init__(self, automator: Automator):
        """
        Initializes the script with an Automator instance.
        """
        self.automator = automator
        self.actions = []

    def add_action(self, action_type: str, **params):
        """
        Adds an action to the script.
        """
        self.actions.append({"type": action_type, "params": params})

    def run(self):
        """
        Executes the script.
        """
        for action in self.actions:
            action_type = action["type"]
            params = action["params"]
            
            if action_type == "click":
                self.automator.click(**params)
            elif action_type == "type":
                self.automator.type_text(**params)
            elif action_type == "wait":
                self.automator.wait(**params)
            elif action_type == "ocr":
                text = self.automator.ocr_roi(**params)
                print(f"OCR Result: {text}")
            else:
                print(f"Unknown action type: {action_type}")

    def save(self, filepath: str):
        """
        Saves the script to a TOML file.
        """
        with open(filepath, "w") as f:
            toml.dump({"actions": self.actions}, f)

    def load(self, filepath: str):
        """
        Loads a script from a TOML file.
        """
        with open(filepath, "r") as f:
            data = toml.load(f)
            self.actions = data.get("actions", [])
