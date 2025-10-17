# Data Model

This document defines the core data entities for the Game Automation Core feature.

## Entity: CaptureTarget

Represents the specific application window being monitored.

- **Attributes**:
    - `handle`: The platform-specific window handle or ID.
    - `title`: The title of the window.
    - `x`: The x-coordinate of the window's top-left corner.
    - `y`: The y-coordinate of the window's top-left corner.
    - `width`: The width of the window.
    - `height`: The height of the window.

## Entity: RegionOfInterest (ROI)

A user-defined rectangle within a CaptureTarget used to focus analysis.

- **Attributes**:
    - `name`: A unique name for the ROI (e.g., "health_bar", "minimap").
    - `x`: The x-coordinate of the ROI relative to the CaptureTarget.
    - `y`: The y-coordinate of the ROI relative to the CaptureTarget.
    - `width`: The width of the ROI.
    - `height`: The height of the ROI.

## Entity: Action

A single, executable operation.

- **Attributes**:
    - `type`: The type of action (e.g., `OCR`, `CLICK`, `WAIT`, `FIND_IMAGE`).
    - `parameters`: A dictionary of parameters for the action.
        - For `OCR`: `roi_name`.
        - For `CLICK`: `x`, `y`, `button` (left, right), `roi_name` (optional, to click center of ROI).
        - For `WAIT`: `duration` (in seconds).
        - For `FIND_IMAGE`: `image_path`, `confidence_threshold`.

## Entity: AutomationScript

An ordered sequence of Actions that define a workflow.

- **Attributes**:
    - `name`: The name of the script.
    - `actions`: A list of Action entities.
    - `trigger`: A condition that starts the script (e.g., hotkey, presence of an image).
