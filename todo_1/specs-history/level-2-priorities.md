# Specification: Task Priorities

## 1. Goal
Implement the ability to assign and manage priorities for tasks.

## 2. Description
Tasks should have a priority level (High, Medium, Low) that can be set during creation or update, and displayed when listing tasks.

## 3. Requirements
- The system must support three priority levels: High, Medium, and Low.
- A default priority (e.g., Medium) should be assigned if none is specified.
- Users should be able to set or change a task's priority.
- The priority level should be visible when listing tasks.

## 4. Acceptance Criteria
- A task can be created with a specified priority (e.g., `add "Task Title" -p High`).
- A task can be updated with a new priority (e.g., `update 1 --priority Low`).
- When listing tasks, the priority of each task is displayed (e.g., `| Prio: High |`).
- If no priority is specified during add/update, the default priority (Medium) is used.
