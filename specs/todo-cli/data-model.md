# Data Model Specification: Todo CLI Application

**Feature**: Todo CLI Application
**Date**: 2026-02-19
**Model Version**: 1.0.0

## Overview

This document specifies the data model for the Todo CLI application, defining the core entities, their attributes, relationships, and validation rules.

## Core Entities

### 1. Task (Todo)

**Description**: Represents a single todo item in the user's task list.

**Attributes**:

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| id | int | Yes | Unique identifier assigned incrementally |
| title | str | Yes | Short descriptive title of the task |
| description | str | No | Detailed description of the task |
| completed | bool | Yes | Completion status of the task |

**Validation Rules**:
- `id` must be a positive integer
- `id` must be unique within the system
- `title` must not be empty or only whitespace
- `title` must be less than 500 characters
- `description` can be empty
- `description` must be less than 2000 characters
- `completed` defaults to False when creating a new task

**State Transitions**:
- `completed` can transition from False to True (mark complete)
- `completed` can transition from True to False (mark incomplete)

**String Representation**:
- Format: `[ID] Title - Description [Status]`
- Status: "(Complete)" if completed=True, "(Pending)" if completed=False
- Example: "[1] Buy groceries - Get milk and bread (Pending)"

## Relationships

### Task Collection
- Tasks are stored in a collection (list/dict) managed by TodoManager
- Each task has a unique `id` within the collection
- Tasks are ordered by insertion sequence (FIFO)

## Data Operations

### Creation
- When creating a new task:
  - Assign next available `id` (incremental from 1)
  - Set `title` from user input
  - Set `description` from user input (empty string if not provided)
  - Set `completed` to False by default

### Update
- When updating a task:
  - Allow modification of `title` and `description`
  - Preserve `id` (immutable)
  - Allow modification of `completed` status separately

### Deletion
- Remove task from the collection
- Future task IDs continue the incremental sequence (don't reuse deleted IDs)

## Constraints

### Identity Constraint
- Each task must have a unique `id`
- IDs are assigned sequentially starting from 1
- Deleted task IDs are not reused

### Data Integrity Constraints
- Title cannot be empty or only whitespace
- Maximum character limits must be enforced
- Boolean values for `completed` field only

### Business Rule Constraints
- New tasks are created with `completed=False` by default
- Task status can be toggled between complete/incomplete multiple times

## Serialization Format

Tasks are represented in the system as Python objects with the above attributes. For display purposes:

```
[ID] Title
    Description
    Status: [Complete/Pending]
```

Example:
```
[1] Buy groceries
    Get milk and bread from the store
    Status: Pending
```

## Error Conditions

### Invalid Data States
- Attempt to create task with empty title
- Attempt to update non-existent task
- Attempt to delete non-existent task
- Attempt to modify immutable `id` field

### Expected Error Responses
- Invalid title: "Title cannot be empty"
- Non-existent task: "Task with ID [X] does not exist"
- Invalid ID: "Invalid task ID format"