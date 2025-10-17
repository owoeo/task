# Research & Decisions

This document outlines the technology choices for the Game Automation Core feature.

## Screen Capture

- **Decision**: `mss`
- **Rationale**: `mss` is a fast, cross-platform screen capture library that is pure Python. It's known for its performance and is a better choice than `Pillow`'s `ImageGrab` on macOS and Linux. It's also simple to use.
- **Alternatives considered**: `Pillow.ImageGrab` (slower on some platforms), platform-specific APIs (more complex to maintain).

## Image Processing

- **Decision**: `opencv-python-headless`
- **Rationale**: OpenCV is the industry standard for computer vision and image processing. It provides all the necessary functions for template matching, image manipulation, and analysis. The `headless` version is preferred as we don't need the GUI components.
- **Alternatives considered**: `Pillow` (less feature-rich for advanced image analysis), `scikit-image` (more focused on scientific imaging).

## Optical Character Recognition (OCR)

- **Decision**: `pytesseract`
- **Rationale**: `pytesseract` is a Python wrapper for Google's Tesseract-OCR Engine. It's powerful, widely used, and supports a variety of languages. It's a good starting point for OCR capabilities.
- **Alternatives considered**: `easyocr` (simpler to set up but can be less accurate), cloud-based OCR services (adds external dependency and cost).

## Input Simulation

- **Decision**: `pynput`
- **Rationale**: `pynput` provides a cross-platform way to control and monitor input devices (mouse and keyboard). It's a well-maintained library that can handle the required input simulation tasks. It also allows for listening to input events, which could be useful for future features (e.g., hotkeys to start/stop automation).
- **Alternatives considered**: `pyautogui` (also a good choice, but `pynput` offers more low-level control and event listening).
