# Game Automation Core

A library for automating game actions based on screen capture.

## Features

*   **Screen Capture**: Capture the screen of a specific window.
*   **Region of Interest (ROI)**: Define specific regions of the screen to focus on.
*   **OCR**: Extract text from ROIs.
*   **Input Simulation**: Simulate mouse clicks and keyboard input.
*   **Scripting**: Create automation scripts to chain actions together.

## Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/your-username/game-automation-core.git
    cd game-automation-core
    ```

2.  Create a virtual environment and install the dependencies:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    pip install .
    ```

## Usage

### Running a Script

You can run an automation script using the CLI.

1.  Create a script file (e.g., `my_script.toml`):
    ```toml
    [[actions]]
    type = "ocr"
    params = { roi_name = "status_text" }

    [[actions]]
    type = "click"
    params = { roi_name = "action_button" }
    ```

2.  Run the script:
    ```bash
    python -m src.cli my_script.toml
    ```

### Library Usage

You can also use the library directly in your Python scripts. See `specs/001-game-automation-core/quickstart.md` for an example.

## Development

See `specs/001-game-automation-core/tasks.md` for the implementation plan and task breakdown.

## Comprehensive Example

A comprehensive example script, `example.py`, is provided in the root directory of this project. It demonstrates all the core features of the library.

To run the example:

```bash
python example.py
```

The script will prompt you to select a window to attach to. It will then perform a series of actions and display a debug overlay showing the process.

## Debug Overlay

To enable the debug overlay, use the `--debug` flag when running a script:

```bash
python -m src.cli my_script.toml --debug
```

Alternatively, you can set `debug_overlay = true` in your `config/config.toml` file.
