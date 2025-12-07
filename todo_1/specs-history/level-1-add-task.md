# Specification: Add Task

## 1. Goal
Implement the functionality to add a new task to the todo list.

## 2. Description
A new task should be added with a title and an optional description.

## 3. Requirements
- The task must have a unique ID.
- The task must have a title (string, required).
- The task must have a description (string, optional).
- The task's initial status should be 'pending' (False).

## 4. Acceptance Criteria
- A new task can be added with a title and description.
- The task is added to the in-memory data store.
- The task has a unique ID and is marked as pending.
