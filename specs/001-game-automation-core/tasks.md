# Tasks: Game Automation Core

**Input**: Design documents from `/specs/001-game-automation-core/`

## Phase 1: Setup (Shared Infrastructure)

- [X] T001 Create project structure: `src/`, `tests/`, `scripts/`, `config/`
- [X] T002 Initialize Python project with `pyproject.toml`
- [X] T003 [P] Add dependencies to `pyproject.toml`: `mss`, `opencv-python-headless`, `pytesseract`, `pynput`, `pytest`
- [X] T004 [P] Configure linting with `ruff` and formatting with `black`

---

## Phase 2: Foundational (Blocking Prerequisites)

- [X] T005 Create the main `Automator` class in `src/automator.py` with placeholder methods as defined in the API contract.
- [X] T006 Implement the window capture logic in `src/capture.py` to find and attach to a window by title.
- [X] T007 Integrate window capture into the `Automator` class `__init__` and `get_window_screenshot` methods.
- [X] T008 [P] Create initial unit tests for window capture in `tests/unit/test_capture.py`.

**Checkpoint**: The system can programmatically connect to a window and capture screenshots.

---

## Phase 3: User Story 1 - Capture Game Window for Analysis (Priority: P1) 🎯 MVP

**Goal**: Allow a user to select a window and see a live feed.

**Independent Test**: A user can run a script that opens a window displaying the content of another target window.

### Tests for User Story 1

- [X] T009 [P] [US1] Write an integration test in `tests/integration/test_us1_capture.py` to verify a window can be selected and a screenshot is returned.

### Implementation for User Story 1

- [X] T010 [US1] Implement a window selection UI (can be a simple CLI prompt first) in `src/cli.py` that lists available windows.
- [X] T011 [US1] Create a `display_feed` function in `src/utils/display.py` that uses OpenCV to show a live feed from the `Automator`'s screenshot captures.

**Checkpoint**: User Story 1 is fully functional and testable.

---

## Phase 4: User Story 2 - Define and Analyze Regions of Interest (Priority: P2)

**Goal**: Allow users to define ROIs on the captured feed.

**Independent Test**: A user can define an ROI and the system can save and retrieve the image for that specific area.

### Tests for User Story 2

- [X] T012 [P] [US2] Write unit tests in `tests/unit/test_automator_roi.py` for adding and retrieving ROIs.

### Implementation for User Story 2

- [X] T013 [US2] Implement `add_roi` and `get_roi_image` methods in the `Automator` class in `src/automator.py`.
- [X] T014 [US2] The `add_roi` method should store ROI coordinates in a dictionary within the `Automator` instance.

**Checkpoint**: User Story 2 is fully functional and testable.

---

## Phase 5: User Story 3 - Extract Text from ROIs using OCR (Priority: P3)

**Goal**: Extract text from a defined ROI.

**Independent Test**: Given an image with text, the system can correctly identify the text within a specified ROI.

### Tests for User Story 3

- [X] T015 [P] [US3] Write a unit test in `tests/unit/test_ocr.py` with a sample image to verify OCR accuracy.

### Implementation for User Story 3

- [X] T016 [US3] Implement the `ocr_roi` method in `src/automator.py` using `pytesseract`.

**Checkpoint**: User Story 3 is fully functional and testable.

---

## Phase 6: User Story 4 - Simulate User Input based on Analysis (Priority: P4)

**Goal**: Simulate mouse and keyboard actions.

**Independent Test**: A script can successfully send a click to a specific coordinate in the target window.

### Tests for User Story 4

- [X] T017 [P] [US4] Write an integration test in `tests/integration/test_us4_input.py` that clicks a button in a mock application window.

### Implementation for User Story 4

- [X] T018 [US4] Implement the `click` and `type_text` methods in `src/automator.py` using `pynput`.
- [X] T019 [US4] Implement the randomization logic for the `click` method as per FR-008.

**Checkpoint**: User Story 4 is fully functional and testable.

---

## Phase 7: Polish & Cross-Cutting Concerns

- [X] T020 [P] Implement the `AutomationScript` class in `src/script.py`.
- [X] T021 [P] Implement loading/saving of `AutomationScript` from/to TOML files in `config/`.
- [X] T022 Create a comprehensive CLI in `src/cli.py` to run scripts and manage configurations.
- [X] T023 [P] Write documentation and usage examples in the `README.md`.
- [X] T024 [P] Add error handling for scenarios like the target window being closed.

## Dependencies & Execution Order

- **Phase 1 & 2** must be completed before any user story work begins.
- **User Stories** can be implemented in priority order (US1 → US2 → US3 → US4).
- Each user story is a prerequisite for the next, as they build upon each other.

## Implementation Strategy

1.  **MVP First**: Complete Phases 1, 2, and 3 to deliver the core value of window capture (User Story 1).
2.  **Incremental Delivery**: Add each subsequent user story phase (4, 5, 6) one by one, ensuring each is independently testable.
3.  **Final Polish**: Complete Phase 7 to make the tool robust and user-friendly.
