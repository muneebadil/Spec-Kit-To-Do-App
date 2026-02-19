---
description: "Task list for Todo CLI application implementation"
---

# Tasks: Todo CLI Application

**Input**: Design documents from `/specs/1-todo-cli/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure per implementation plan
- [ ] T002 Create src/models/, src/managers/, src/cli/ directories
- [ ] T003 Create tests/unit/, tests/integration/ directories

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T004 Create basic project configuration files
- [ ] T005 Create pyproject.toml for UV package management
- [ ] T006 Create README.md structure

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks to their todo list with title and description, assigning unique IDs with default incomplete status

**Independent Test**: User can run the CLI application, choose the add task option, enter a title and description, and see the task added with a unique ID and pending status

### Implementation for User Story 1

- [ ] T007 [P] [US1] Create Todo class in src/models/todo.py
- [ ] T008 [P] [US1] Create TodoManager class in src/managers/todo_manager.py
- [ ] T009 [US1] Implement add_task method in TodoManager
- [ ] T010 [US1] Implement main CLI menu in src/cli/main.py
- [ ] T011 [US1] Implement add task functionality in CLI interface

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Enable users to view all tasks with ID, title, description, and completion status

**Independent Test**: User can run the CLI application, choose the view tasks option, and see all existing tasks with their details and status

### Implementation for User Story 2

- [ ] T012 [P] [US2] Implement get_all_tasks method in TodoManager
- [ ] T013 [US2] Implement view tasks functionality in CLI interface
- [ ] T014 [US2] Update Todo class to include string representation

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Task Details (Priority: P2)

**Goal**: Enable users to modify the title or description of an existing task by specifying the task ID, with validation to ensure the task exists

**Independent Test**: User can run the CLI application, choose the update task option, enter a valid task ID, modify title or description, and see the changes reflected

### Implementation for User Story 3

- [ ] T015 [P] [US3] Implement update_task method in TodoManager
- [ ] T016 [US3] Implement update task functionality in CLI interface
- [ ] T017 [US3] Add validation for task existence in update operations

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently

---

## Phase 6: User Story 4 - Delete Tasks (Priority: P2)

**Goal**: Enable users to remove tasks from their todo list by specifying the task ID, with validation to ensure the task exists before deletion

**Independent Test**: User can run the CLI application, choose the delete task option, enter a valid task ID, and see the task removed from the list

### Implementation for User Story 4

- [ ] T018 [P] [US4] Implement delete_task method in TodoManager
- [ ] T019 [US4] Implement delete task functionality in CLI interface
- [ ] T020 [US4] Add validation for task existence in delete operations

**Checkpoint**: At this point, User Stories 1, 2, 3, AND 4 should all work independently

---

## Phase 7: User Story 5 - Mark Tasks Complete/Incomplete (Priority: P1)

**Goal**: Enable users to toggle the completion status of tasks by marking them as complete or incomplete by specifying the task ID

**Independent Test**: User can run the CLI application, choose the mark complete/incomplete option, enter a task ID, and see the status toggle appropriately

### Implementation for User Story 5

- [ ] T021 [P] [US5] Implement mark_complete method in TodoManager
- [ ] T022 [US5] Implement mark complete/incomplete functionality in CLI interface
- [ ] T023 [US5] Add toggle functionality for task completion status

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T024 [P] Documentation updates in README.md
- [ ] T025 Code cleanup and refactoring across all modules
- [ ] T026 [P] Create CLAUDE.md with project instructions
- [ ] T027 Error handling improvements across all modules
- [ ] T028 Run quickstart validation
- [ ] T029 Create requirements.txt file

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all foundational components for User Story 1 together:
Task: "Create Todo class in src/models/todo.py"
Task: "Create TodoManager class in src/managers/todo_manager.py"

# Launch implementation tasks together:
Task: "Implement add_task method in TodoManager"
Task: "Implement main CLI menu in src/cli/main.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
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
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [US1], [US2], [US3], [US4], [US5] labels map tasks to specific user stories for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence