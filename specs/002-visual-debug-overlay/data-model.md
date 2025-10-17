# Data Model

This document defines the core data entities for the Visual Debug Overlay feature.

## Entity: Overlay

Represents the debug window itself.

- **Attributes**:
    - `title`: The title of the overlay window.
    - `width`: The width of the overlay window.
    - `height`: The height of the overlay window.
    - `is_visible`: A boolean indicating whether the overlay is currently shown.

## Entity: VisualMarker

A temporary visual element on the overlay.

- **Attributes**:
    - `type`: The type of marker (e.g., `RECTANGLE`, `CIRCLE`, `TEXT`).
    - `position`: A tuple `(x, y)` representing the top-left corner of the marker.
    - `size`: A tuple `(width, height)` for rectangles, or a radius for circles.
    - `color`: A tuple `(B, G, R)` representing the color of the marker.
    - `thickness`: The thickness of the line for shapes.
    - `text`: The text content for text markers.
    - `duration`: The duration in seconds for the marker to be displayed (0 for permanent).
