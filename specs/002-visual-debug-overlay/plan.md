# Implementation Plan: Visual Debug Overlay

**Branch**: `002-visual-debug-overlay` | **Date**: 2025-10-17 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/002-visual-debug-overlay/spec.md`

**Note**: This template is filled in by the `/speckit.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

This feature introduces a real-time visual debug overlay. It will display the captured screen in a separate window with visual indicators for Regions of Interest (ROIs), OCR/image search results, and simulated clicks. The goal is to provide clear, immediate feedback to the user to help them build and debug automation scripts more effectively.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: `opencv-python-headless` (for drawing overlays)
**Storage**: N/A
**Testing**: `pytest`
**Target Platform**: Cross-platform (Windows, macOS, Linux)
**Project Type**: Library extension
**Performance Goals**: >20 FPS for the overlay window; <10% CPU utilization increase
**Constraints**: The overlay should not significantly impact the performance of the main automation task.
**Scale/Scope**: Single-user desktop application
## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*


- **Performance**: Does the proposed design prioritize efficient frame capture and processing?
- **Reliability**: Does the plan account for error handling and recovery from unexpected game states?
- **Modularity**: Is the feature broken down into reusable components?
- **Configurability**: Are key parameters externalized to configuration files?
- **Testing**: Does the plan include unit and integration tests for the new functionality?
- **Ethical Use**: Does the feature adhere to the principle of responsible automation?


## Project Structure

### Documentation (this feature)

```
specs/[###-feature]/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output (/speckit.plan command)
├── data-model.md        # Phase 1 output (/speckit.plan command)
├── quickstart.md        # Phase 1 output (/speckit.plan command)
├── contracts/           # Phase 1 output (/speckit.plan command)
└── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
```

### Source Code (repository root)
<!--
  ACTION REQUIRED: Replace the placeholder tree below with the concrete layout
  for this feature. Delete unused options and expand the chosen structure with
  real paths (e.g., apps/admin, packages/something). The delivered plan must
  not include Option labels.
-->

```
# [REMOVE IF UNUSED] Option 1: Single project (DEFAULT)
src/
├── models/
├── services/
├── cli/
└── lib/

tests/
├── contract/
├── integration/
└── unit/

# [REMOVE IF UNUSED] Option 2: Web application (when "frontend" + "backend" detected)
backend/
├── src/
│   ├── models/
│   ├── services/
│   └── api/
└── tests/

frontend/
├── src/
│   ├── components/
│   ├── pages/
│   └── services/
└── tests/

# [REMOVE IF UNUSED] Option 3: Mobile + API (when "iOS/Android" detected)
api/
└── [same as backend above]

ios/ or android/
└── [platform-specific structure: feature modules, UI flows, platform tests]
```

**Structure Decision**: [Document the selected structure and reference the real
directories captured above]

## Complexity Tracking

*Fill ONLY if Constitution Check has violations that must be justified*

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |

