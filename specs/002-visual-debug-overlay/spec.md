# Feature Specification: Visual Debug Overlay

**Feature Branch**: `002-visual-debug-overlay`  
**Created**: 2025-10-17  
**Status**: Draft  
**Input**: User description: "我需要在运行的时候有一个实时显示的窗口，表示ocr 或者图片查找出的结果与点击的区域"

## User Scenarios & Testing *(mandatory)*

## Clarifications

### Session 2025-10-17
- Q: What should happen if the debug overlay window is closed while an automation script is running? → A: The script continues to run without the overlay.


### User Story 1 - Display Real-time Debug Overlay (Priority: P1)

As a user, I want to see a real-time window that mirrors the captured screen and displays visual overlays, so I can understand what the automation is doing at a glance.

**Why this priority**: This is the core of the feature, providing the canvas for all other visual feedback.

**Independent Test**: The system can display a window that shows a live feed of the captured application, which can be enabled or disabled.

**Acceptance Scenarios**:

1. **Given** the automation script is running, **When** the debug overlay is enabled, **Then** a new window appears showing the captured screen content.
2. **Given** the debug overlay is active, **When** the content of the captured window changes, **Then** the overlay window updates in near real-time.

---

### User Story 2 - Visualize Regions of Interest (ROIs) (Priority: P2)

As a user, I want all defined ROIs to be drawn as persistent rectangles on the debug overlay, so I can confirm they are in the correct position.

**Why this priority**: Visualizing ROIs is the most common and critical debugging need to ensure the automation is looking at the right place.

**Independent Test**: When an ROI is defined, a corresponding rectangle appears on the debug overlay at the correct coordinates.

**Acceptance Scenarios**:

1. **Given** the debug overlay is active, **When** an ROI named "health_bar" is defined at (x:10, y:20, w:100, h:10), **Then** a rectangle is drawn on the overlay at those exact coordinates.

---

### User Story 3 - Show OCR and Image Search Results (Priority: P3)

As a user, I want the results of OCR and image search operations to be displayed as text or bounding boxes on the overlay, directly next to the ROI or area where they were found.

**Why this priority**: This provides immediate feedback on what the system is "seeing" and interpreting.

**Independent Test**: When OCR recognizes text in an ROI, that text is displayed on the overlay.

**Acceptance Scenarios**:

1. **Given** an OCR action is performed on an ROI, **When** the text "Player1" is recognized, **Then** the string "Player1" is displayed on the overlay adjacent to the ROI.
2. **Given** an image search finds a target image, **When** the image is located at (x:50, y:60), **Then** a bounding box is drawn on the overlay around that location.

---

### User Story 4 - Indicate Click Actions (Priority: P4)

As a user, I want to see a temporary visual marker (e.g., a circle or crosshair) on the overlay at the exact coordinates where a simulated mouse click is performed, so I can verify the click location.

**Why this priority**: This confirms that the automation is interacting with the correct UI element.

**Independent Test**: When a click action is executed, a circle appears on the overlay at the click coordinates for a brief period.

**Acceptance Scenarios**:

1. **Given** a click action is performed at (x:123, y:456), **When** the action is executed, **Then** a red circle appears on the overlay centered at (123, 456) and disappears after 500ms.

---

### Edge Cases

- If the debug window is closed while the automation is running, the script will continue to run without the visual overlay. The overlay can be re-enabled if the feature is designed to support it.
- How does the overlay handle rapid updates without flickering or causing performance issues?
- What happens if multiple text results or image matches overlap? How are they displayed to remain readable?

## Requirements *(mandatory)*

*NOTE: All requirements must align with the principles defined in the project constitution (`.specify/memory/constitution.md`).*

### Functional Requirements

- **FR-001**: The system MUST display a window that shows a real-time feed of the captured application window.
- **FR-002**: The system MUST draw semi-transparent rectangles on the overlay to represent all defined ROIs.
- **FR-003**: When an OCR action is performed, the recognized text MUST be displayed on the overlay, positioned near the corresponding ROI.
- **FR-004**: When an image search is performed, a bounding box MUST be drawn on the overlay around the found image.
- **FR-005**: When a click action is performed, a visual marker (e.g., a red circle) MUST appear on the overlay at the click coordinates for a short duration (e.g., 500ms).
- **FR-006**: The debug overlay window MUST be optional and can be enabled or disabled via a configuration setting or command-line flag.

### Key Entities *(include if feature involves data)*

- **Overlay**: Represents the debug window itself. Key attributes: title, dimensions, visibility state.
- **VisualMarker**: A temporary visual element on the overlay. Key attributes: type (e.g., circle, rectangle, text), position, size, color, duration.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: The debug overlay window MUST update at a minimum of 20 frames per second.
- **SC-002**: The performance overhead of enabling the debug overlay MUST not increase the CPU usage of the automation process by more than 10%.
- **SC-003**: All overlay elements (ROIs, text, markers) MUST be rendered on the correct coordinates with less than 5 pixels of error.
- **SC-004**: Users can successfully debug a simple script by observing the overlays, leading to a 50% reduction in time spent identifying incorrect ROI positions or click targets.