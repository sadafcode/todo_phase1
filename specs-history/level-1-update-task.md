# Specification: Update Task

## 1. Goal
Implement the functionality to update an existing task's title and/or description.

## 2. Description
Users should be able to modify the title and description of a task identified by its ID.

## 3. Requirements
- The task to be updated must be identified by its unique ID.
- Users should be able to update the title.
- Users should be able to update the description.
- If the ID does not exist, an appropriate error or message should be handled.

## 4. Acceptance Criteria
- A task's title and/or description can be updated using its ID.
- The changes are reflected in the task's data.
- If an invalid ID is provided, the system handles it gracefully.
