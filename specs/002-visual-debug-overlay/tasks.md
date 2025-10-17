# Tasks: Visual Debug Overlay

**Input**: Design documents from `/specs/002-visual-debug-overlay/`

## Phase 1: Setup

- [X] T001 Create a new module `src/overlay.py` for the debug overlay.

---

## Phase 2: Foundational

- [X] T002 In `src/automator.py`, add a new instance variable `self.debug_overlay_enabled = False`.
- [X] T003 In `src/automator.py`, implement `enable_debug_overlay` and `disable_debug_overlay` methods to toggle the `self.debug_overlay_enabled` flag.
- [X] T004 In `src/overlay.py`, create an `Overlay` class with methods to `show()` and `hide()` a window.

---

## Phase 3: User Story 1 - Display Real-time Debug Overlay

**Goal**: Display a real-time feed of the captured screen in a separate window.

**Independent Test**: Enabling the debug overlay opens a window that mirrors the captured screen.

### Implementation for User Story 1

- [X] T005 [US1] In `src/automator.py`, modify the `get_window_screenshot` method to call a new `update_overlay` method in `src/overlay.py` if the overlay is enabled.
- [X] T006 [US1] In `src/overlay.py`, implement the `update_overlay` method to display the captured image using `cv2.imshow()`.

---

## Phase 4: User Story 2 - Visualize Regions of Interest (ROIs)

**Goal**: Draw all defined ROIs on the overlay.

**Independent Test**: When an ROI is added, it is drawn on the debug overlay.

### Implementation for User Story 2

- [X] T007 [US2] In `src/automator.py`, modify the `add_roi` method to call a new `draw_rectangle` method in `src/overlay.py`.
- [X] T008 [US2] In `src/overlay.py`, implement the `draw_rectangle` method to draw a rectangle on the overlay image.

---

## Phase 5: User Story 3 - Show OCR and Image Search Results

**Goal**: Display OCR and image search results on the overlay.

**Independent Test**: OCR results are displayed as text on the overlay.

### Implementation for User Story 3

- [X] T009 [US3] In `src/automator.py`, modify the `ocr_roi` method to call `draw_text` in `src/overlay.py` with the OCR result.
- [X] T010 [US3] In `src/overlay.py`, implement the `draw_text` method.
- [X] T011 [P] [US3] In `src/automator.py`, modify the `find_image_on_screen` method to draw a bounding box on the overlay.

---

## Phase 6: User Story 4 - Indicate Click Actions

**Goal**: Show a visual marker for click actions.

**Independent Test**: A circle is drawn on the overlay at the click location.

### Implementation for User Story 4

- [X] T012 [US4] In `src/automator.py`, modify the `click` method to call `draw_click_marker` in `src/overlay.py`.
- [X] T013 [US4] In `src/overlay.py`, implement `draw_click_marker` to draw a temporary circle.

---

## Phase 7: Polish & Cross-Cutting Concerns

- [X] T014 [P] In `src/cli.py`, add a `--debug` flag to enable the overlay.
- [X] T015 In `config/`, add a `debug_overlay` option to the configuration file.
- [X] T016 [P] Update the `README.md` with instructions on how to use the debug overlay.
