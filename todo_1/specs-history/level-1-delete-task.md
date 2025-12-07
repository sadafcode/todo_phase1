# Specification: Delete Task

## 1. Goal
Implement the functionality to delete an existing task from the todo list.

## 2. Description
A task can be removed from the list by its unique ID.

## 3. Requirements
- The task to be deleted must be identified by its unique ID.
- If the ID does not exist, an appropriate error or message should be handled.

## 4. Acceptance Criteria
- A task can be successfully deleted using its ID.
- The deleted task is no longer present in the todo list.
- If an invalid ID is provided, the system handles it gracefully (e.g., prints an error message).
