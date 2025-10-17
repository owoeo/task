# Feature Specification: Comprehensive Example Code

**Feature Branch**: `003-comprehensive-example-code`  
**Created**: 2025-10-17  
**Status**: Draft  
**Input**: User description: "我需要同时维护一份完整的使用示例代码"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Understand Core Features through a Single Example (Priority: P1)

As a developer, I want a single, comprehensive Python script that demonstrates all the core features of the library, so I can quickly understand how to integrate it into my own projects.

**Why this priority**: A good example is the best form of documentation and significantly lowers the barrier to entry for new users.

**Independent Test**: A developer can read the example script and identify how to perform key actions like OCR and clicking.

**Acceptance Scenarios**:

1. **Given** a developer has cloned the repository, **When** they open the `example.py` file, **Then** they find clear, commented code for window capture, ROI definition, OCR, and input simulation.

---

### User Story 2 - Run a Demo out-of-the-box (Priority: P2)

As a new user, I want a runnable example script that I can execute without any modification (other than selecting a window), so I can immediately see the library's capabilities in action.

**Why this priority**: A runnable demo provides immediate gratification and proves that the library is working as expected.

**Independent Test**: A user can execute the `example.py` script, select a window, and see the automation perform its pre-defined steps.

**Acceptance Scenarios**:

1. **Given** the project dependencies are installed, **When** a user runs `python example.py`, **Then** they are prompted to select a window and the script executes its automation sequence.

---

### Edge Cases

- What happens if the target application or game required by the example is not running?
- How does the example script handle cases where OCR might fail or a target image for searching is not found?

## Requirements *(mandatory)*

*NOTE: All requirements must align with the principles defined in the project constitution (`.specify/memory/constitution.md`).*

### Functional Requirements

- **FR-001**: The project MUST include a standalone Python script named `example.py` in the root directory.
- **FR-002**: The `example.py` script MUST demonstrate the following sequence of actions:
    1.  Prompting the user to select a window.
    2.  Initializing the `Automator`.
    3.  Enabling the debug overlay.
    4.  Defining at least two distinct Regions of Interest (ROIs).
    5.  Performing an OCR action on one ROI.
    6.  Performing an image search action within the window.
    7.  Performing a click action on a specific coordinate or ROI.
- **FR-003**: The script MUST be heavily commented, with each line or block of code explained clearly.
- **FR-004**: The `README.md` file MUST be updated to include clear instructions on how to run the `example.py` script.

### Key Entities *(include if feature involves data)*

This feature is primarily about documentation and examples; no new data entities are introduced.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A developer with no prior knowledge of the library can successfully run the `example.py` script and understand its output within 10 minutes.
- **SC-002**: The example script MUST run without errors, assuming a valid window is selected and all required dependencies are installed.
- **SC-003**: The code quality of the example script, as measured by a linter like `ruff`, MUST be high, with no major violations.