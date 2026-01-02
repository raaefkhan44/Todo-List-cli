# Tasks: Todo In-Memory Console Application

**Input**: Design documents from `/specs/002-todo-cli-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/
**Tests**: Tests are OPTIONAL for this feature - not explicitly requested in spec

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- Source code: `src/`
- Tests: `tests/` at repository root

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan in src/
- [X] T002 Create tests/ directory structure with unit/ and integration/ subdirectories
- [X] T003 [P] Create src/__init__.py and tests/__init__.py files
- [X] T004 [P] Verify Python 3.13+ is available and UV is configured

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**CRITICAL**: No user story work can begin until this phase is complete

- [X] T005 Create Task dataclass in src/models/task.py with id, title, description, completed fields
- [X] T006 [P] Create src/models/__init__.py exporting Task
- [X] T007 Implement TaskRepository in src/services/task_repository.py with add, get_all, get_by_id, update, delete methods
- [X] T008 [P] Create src/services/__init__.py exporting TaskRepository
- [X] T009 Configure error handling for task not found scenarios

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Tasks (Priority: P1)

**Goal**: Users can create new tasks with title and optional description

**Independent Test**: Can be fully tested by adding a task and verifying it appears in the task list with correct attributes

### Implementation for User Story 1

- [X] T010 [US1] Create input validation for task title in src/services/task_repository.py (non-empty, max 200 chars)
- [X] T011 [US1] Implement add_task method with auto-incrementing ID generation in src/services/task_repository.py
- [X] T012 [US1] Create CLI input handler for task title in src/cli/menu.py
- [X] T013 [P] [US1] Create CLI input handler for optional task description in src/cli/menu.py
- [X] T014 [US1] Wire Add Task menu option to TaskRepository.add_task in src/cli/menu.py
- [X] T015 [US1] Add success message output "Task created successfully! ID: {id}" in src/cli/menu.py
- [X] T016 [US1] Add error handling for empty title with message "Error: Task title cannot be empty." in src/cli/menu.py

**Checkpoint**: User Story 1 complete - can add tasks with validation

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Users can see all their tasks with ID, title, description, and completion status

**Independent Test**: Can be fully tested by adding multiple tasks and verifying all appear in the list

### Implementation for User Story 2

- [X] T017 [US2] Implement get_all_tasks method returning formatted list in src/services/task_repository.py
- [X] T018 [US2] Create task list display formatter in src/cli/menu.py
- [X] T019 [US2] Handle empty state with message "No tasks yet. Add a task to get started!" in src/cli/menu.py
- [X] T020 [US2] Wire View Tasks menu option to TaskRepository.get_all_tasks in src/cli/menu.py
- [X] T021 [US2] Format task output with ID, status ([Complete]/[Incomplete]), title in src/cli/menu.py
- [X] T022 [US2] Add task count summary "Total: {count} tasks" in src/cli/menu.py

**Checkpoint**: User Stories 1 AND 2 complete - can add and view tasks

---

## Phase 5: User Story 3 - Update Task (Priority: P1)

**Goal**: Users can modify task title and/or description by ID

**Independent Test**: Can be fully tested by updating a task and verifying the changes are reflected

### Implementation for User Story 3

- [X] T023 [US3] Implement update_task method with title/description updates in src/services/task_repository.py
- [X] T024 [US3] Create input validation for task ID in src/cli/menu.py
- [X] T025 [P] [US3] Create input handler for new title (optional, keep current) in src/cli/menu.py
- [X] T026 [P] [US3] Create input handler for new description (optional, keep current) in src/cli/menu.py
- [X] T027 [US3] Wire Update Task menu option to TaskRepository.update_task in src/cli/menu.py
- [X] T028 [US3] Add error handling for invalid ID format with message "Error: Please enter a valid number." in src/cli/menu.py
- [X] T029 [US3] Add error handling for task not found with message "Error: Task {id} not found." in src/cli/menu.py
- [X] T030 [US3] Add success message "Task {id} updated successfully!" in src/cli/menu.py

**Checkpoint**: User Stories 1, 2, AND 3 complete - can add, view, and update tasks

---

## Phase 6: User Story 4 - Delete Task (Priority: P1)

**Goal**: Users can remove tasks by ID

**Independent Test**: Can be fully tested by deleting a task and verifying it no longer appears in the list

### Implementation for User Story 4

- [X] T031 [US4] Implement delete_task method in src/services/task_repository.py
- [X] T032 [US4] Create input validation for task ID in src/cli/menu.py
- [X] T033 [US4] Wire Delete Task menu option to TaskRepository.delete_task in src/cli/menu.py
- [X] T034 [US4] Add error handling for invalid ID format with message "Error: Please enter a valid number." in src/cli/menu.py
- [X] T035 [US4] Add error handling for task not found with message "Error: Task {id} not found." in src/cli/menu.py
- [X] T036 [US4] Add success message "Task {id} deleted successfully!" in src/cli/menu.py

**Checkpoint**: User Stories 1-4 complete - can add, view, update, and delete tasks

---

## Phase 7: User Story 5 - Mark Complete/Incomplete (Priority: P1)

**Goal**: Users can toggle task completion status by ID

**Independent Test**: Can be fully tested by toggling task status and verifying the change

### Implementation for User Story 5

- [X] T037 [US5] Implement toggle_complete method in src/services/task_repository.py
- [X] T038 [US5] Create input validation for task ID in src/cli/menu.py
- [X] T039 [US5] Create input handler for status choice (c)omplete or (i)ncomplete in src/cli/menu.py
- [X] T040 [US5] Wire Mark Complete/Incomplete menu option to TaskRepository.toggle_complete in src/cli/menu.py
- [X] T041 [US5] Add error handling for invalid ID format with message "Error: Please enter a valid number." in src/cli/menu.py
- [X] T042 [US5] Add error handling for task not found with message "Error: Task {id} not found." in src/cli/menu.py
- [X] T043 [US5] Add error handling for invalid status choice with message "Error: Please enter 'c' for complete or 'i' for incomplete." in src/cli/menu.py
- [X] T044 [US5] Add success message "Task {id} marked as Complete!" or "marked as Incomplete!" in src/cli/menu.py

**Checkpoint**: All user stories complete - all 5 features functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T045 [P] Implement main menu loop in src/main.py with options 1-6
- [X] T046 [P] Add Exit option handling with "Goodbye! Thanks for Todo App." message in src/main.py
- [X] T047 [P] Add invalid menu selection handling with "Error: Please enter a number between 1 and 6." in src/main.py
- [X] T048 [P] Handle Keyboard Interrupt (Ctrl+C) gracefully in src/main.py
- [X] T049 [P] Create pyproject.toml or setup.py for package configuration
- [X] T050 [P] Create README.md with usage instructions

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phases 3-7)**: All depend on Foundational phase completion
  - User stories can proceed in parallel (if staffed)
  - Or sequentially in priority order (US1 → US2 → US3 → US4 → US5)
- **Polish (Phase 8)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (Add Tasks)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (View Tasks)**: Can start after Foundational (Phase 2) - Can integrate with US1
- **User Story 3 (Update Task)**: Can start after Foundational (Phase 2) - Can integrate with US1/US2
- **User Story 4 (Delete Task)**: Can start after Foundational (Phase 2) - Can integrate with US1/US2
- **User Story 5 (Mark Complete)**: Can start after Foundational (Phase 2) - Can integrate with US1/US2

### Within Each User Story

- Core implementation (repository methods) before CLI integration
- Repository methods before menu handlers
- Success paths before error handling
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational is done, all user stories can start in parallel (if team capacity allows)
- Model and service tasks within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch these tasks together for US1:
Task T010: Implement add_task method with ID generation
Task T011: Create CLI input handler for title
Task T012: Create CLI input handler for description (parallel with T011)
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test adding tasks independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1 (Add Tasks)
   - Developer B: User Story 2 (View Tasks)
   - Developer C: User Stories 3-5 (Update, Delete, Mark Complete)
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence

---

**Total Tasks**: 50
**Completed Tasks**: 50 (100%)
**Parallelizable Tasks**: 18 ([P] marked)
**User Stories**: 5 (US1-US5)
**Status**: ALL TASKS COMPLETED
