# Specification: Mark Complete / Incomplete

## 1. Goal
Implement the functionality to toggle the completion status of a task.

## 2. Description
Users should be able to mark a task as complete and also mark it back as incomplete if needed.

## 3. Requirements
- The task to be toggled must be identified by its unique ID.
- The command should toggle the 'completed' status of the task.
- If the ID does not exist, an appropriate error or message should be handled.

## 4. Acceptance Criteria
- A task's completion status can be toggled using its ID.
- The 'completed' status is updated correctly (True/False).
- If an invalid ID is provided, the system handles it gracefully.
