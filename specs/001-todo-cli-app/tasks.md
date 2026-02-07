---

description: "Task list for Todo CLI application implementation"
---

# Tasks: Todo CLI Application

**Input**: Design documents from `/specs/001-todo-cli-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan with src/, tests/, .specify/ directories
- [ ] T002 Initialize Python 3.13+ project with UV package manager and dependencies
- [ ] T003 [P] Configure linting (PEP 8) and formatting tools, type checking
- [x] T004 Create pyproject.toml with project metadata
- [x] T005 Create .python-version file for UV

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T006 Create base Task model with id, title, description, completed attributes in src/models/task.py
- [x] T007 [P] Implement TodoManager for managing tasks in memory in src/models/task.py
- [x] T008 [P] Setup CLI interface structure with menu options in src/cli/interface.py
- [x] T009 Create base models/entities that all stories depend on
- [x] T010 Configure error handling and user-friendly messaging infrastructure
- [x] T011 Setup proper type hints and docstrings framework
- [x] T012 Implement main application loop in src/main.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks with title and optional description, assigning unique IDs and marking as incomplete by default.

**Independent Test**: Can be fully tested by launching the app, adding a task with a title and optional description, and verifying that the task appears in the list with a unique ID and incomplete status.

### Implementation for User Story 1

- [x] T013 [P] [US1] Implement add_task method in TodoManager class in src/models/task.py
- [x] T014 [P] [US1] Create add task handler in CLI interface in src/cli/interface.py
- [x] T015 [US1] Connect add task command to main loop in src/main.py
- [x] T016 [US1] Add input validation for non-empty title in src/cli/interface.py
- [x] T017 [US1] Add error handling for invalid inputs in src/cli/interface.py
- [x] T018 [US1] Display updated task list after adding in src/cli/interface.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View/List All Tasks (Priority: P1)

**Goal**: Allow users to see all their tasks at once in a clean, readable format showing ID, Title, Description (truncated if too long), and status ([ ] for incomplete, [x] for complete).

**Independent Test**: Can be fully tested by adding multiple tasks and then viewing the list to verify all tasks are displayed correctly with proper formatting.

### Implementation for User Story 2

- [x] T019 [P] [US2] Implement list_tasks method in TodoManager class in src/models/task.py
- [x] T020 [P] [US2] Create list tasks handler in CLI interface in src/cli/interface.py
- [x] T021 [US2] Connect list tasks command to main loop in src/main.py
- [x] T022 [US2] Format output as table with ID, Title, Description, Status in src/cli/interface.py
- [x] T023 [US2] Implement description truncation for long descriptions in src/cli/interface.py
- [x] T024 [US2] Handle case when no tasks exist in src/cli/interface.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Existing Task (Priority: P2)

**Goal**: Allow users to modify an existing task's title or description by specifying the task ID.

**Independent Test**: Can be fully tested by adding a task, updating its details by ID, and verifying the changes are reflected in the system.

### Implementation for User Story 3

- [x] T025 [P] [US3] Implement update_task method in TodoManager class in src/models/task.py
- [x] T026 [P] [US3] Create update task handler in CLI interface in src/cli/interface.py
- [x] T027 [US3] Connect update task command to main loop in src/main.py
- [x] T028 [US3] Add validation for existing task ID in src/models/task.py
- [x] T029 [US3] Preserve unchanged fields when updating in src/models/task.py
- [x] T030 [US3] Display updated task list after update in src/cli/interface.py

**Checkpoint**: All user stories (US1, US2, US3) should now be independently functional

---

## Phase 6: User Story 4 - Delete Task (Priority: P2)

**Goal**: Allow users to remove a task from their list by providing the task ID.

**Independent Test**: Can be fully tested by adding tasks, deleting one by ID, and verifying it's removed from the system while others remain.

### Implementation for User Story 4

- [x] T031 [P] [US4] Implement delete_task method in TodoManager class in src/models/task.py
- [x] T032 [P] [US4] Create delete task handler in CLI interface in src/cli/interface.py
- [x] T033 [US4] Connect delete task command to main loop in src/main.py
- [x] T034 [US4] Add validation for existing task ID in src/models/task.py
- [x] T035 [US4] Handle case when deleting last remaining task in src/cli/interface.py
- [x] T036 [US4] Display updated task list after deletion in src/cli/interface.py

**Checkpoint**: All user stories (US1, US2, US3, US4) should now be independently functional

---

## Phase 7: User Story 5 - Mark Task Complete/Incomplete (Priority: P2)

**Goal**: Allow users to toggle the completion status of a task by providing the task ID.

**Independent Test**: Can be fully tested by adding a task, marking it complete/incomplete by ID, and verifying the status change is reflected in the system.

### Implementation for User Story 5

- [x] T037 [P] [US5] Implement mark_task method in TodoManager class in src/models/task.py
- [x] T038 [P] [US5] Create mark task handler in CLI interface in src/cli/interface.py
- [x] T039 [US5] Connect mark task command to main loop in src/main.py
- [x] T040 [US5] Add validation for existing task ID in src/models/task.py
- [x] T041 [US5] Toggle completion status correctly in src/models/task.py
- [x] T042 [US5] Display updated task list after marking in src/cli/interface.py

**Checkpoint**: All user stories (US1, US2, US3, US4, US5) should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T043 [P] Documentation updates in docs/
- [ ] T044 Code cleanup and refactoring to maintain simplicity and readability
- [ ] T045 Performance optimization to ensure efficient operations (O(1) or O(n))
- [ ] T046 [P] Additional unit tests (if requested) in tests/unit/
- [ ] T047 Security hardening for input validation
- [ ] T048 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- [x] Setup (Phase 1): No dependencies - can start immediately
- [x] Foundational (Phase 2): Depends on Setup completion - BLOCKS all user stories
- [x] User Stories (Phase 3+): All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- [ ] Polish (Final Phase): Depends on all desired user stories being complete

### User Story Dependencies

- [x] User Story 1 (P1): Can start after Foundational (Phase 2) - No dependencies on other stories
- [x] User Story 2 (P1): Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- [x] User Story 3 (P2): Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- [x] User Story 4 (P2): Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- [x] User Story 5 (P2): Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

- [x] Models before services
- [x] Services before endpoints
- [x] Core implementation before integration
- [x] Story complete before moving to next priority

### Parallel Opportunities

- [x] All Setup tasks marked [P] can run in parallel
- [x] All Foundational tasks marked [P] can run in parallel (within Phase 2)
- [x] Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- [x] Models within a story marked [P] can run in parallel
- [x] Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all models for User Story 1 together:
Task: "Implement add_task method in TodoManager class in src/models/task.py"
Task: "Create add task handler in CLI interface in src/cli/interface.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. [x] Complete Phase 1: Setup
2. [x] Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. [x] Complete Phase 3: User Story 1
4. [x] **STOP and VALIDATE**: Test User Story 1 independently
5. [x] Deploy/demo if ready

### Incremental Delivery

1. [x] Complete Setup + Foundational → Foundation ready
2. [x] Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. [x] Add User Story 2 → Test independently → Deploy/Demo
4. [x] Add User Story 3 → Test independently → Deploy/Demo
5. [x] Add User Story 4 → Test independently → Deploy/Demo
6. [x] Add User Story 5 → Test independently → Deploy/Demo
7. [x] Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. [x] Team completes Setup + Foundational together
2. Once Foundational is done:
   - [x] Developer A: User Story 1
   - [x] Developer B: User Story 2
   - [x] Developer C: User Story 3
   - [x] Developer D: User Story 4
   - [x] Developer E: User Story 5
3. [x] Stories complete and integrate independently

---

## Notes

- [x] [P] tasks = different files, no dependencies
- [x] [Story] label maps task to specific user story for traceability
- [x] Each user story should be independently completable and testable
- [x] Commit after each task or logical group
- [x] Stop at any checkpoint to validate story independently
- [x] Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
- [x] Ensure all code follows constitution principles: PEP 8 styling, type hints, docstrings, modular design