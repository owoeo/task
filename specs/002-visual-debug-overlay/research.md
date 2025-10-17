# Research & Decisions

This document outlines the technology choices for the Visual Debug Overlay feature.

## Overlay Rendering

- **Decision**: `OpenCV`
- **Rationale**: `OpenCV` is already a project dependency and provides all the necessary functions for drawing shapes (rectangles, circles) and text on images. Using the existing dependency simplifies the implementation and avoids adding new ones. The performance of `OpenCV`'s drawing functions is more than sufficient for this feature.
- **Alternatives considered**: `Pillow` (also already a dependency, but `OpenCV` is generally faster for this type of real-time drawing), creating a custom GUI with `tkinter` or `PyQt` (significantly more complex and not necessary for this feature).
