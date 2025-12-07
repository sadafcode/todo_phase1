# Specification: Search, Filter, and Sort Tasks

This document covers the Level 2 features for searching, filtering, and sorting tasks in the Todo CLI application.

---

## 1. Search Tasks

### Goal
Enable users to find tasks based on keywords in their title or description.

### Requirements
- A command (e.g., `search <keyword>`) should allow searching.
- Search should be case-insensitive.
- Search should match keywords present in the task title or description.

### Acceptance Criteria
- The `search` command returns tasks that contain the keyword in their title or description.
- Search is case-insensitive.
- If no tasks match, an appropriate message is displayed.

---

## 2. Filter Tasks

### Goal
Allow users to view tasks based on specific criteria.

### Requirements
- The `list` command should support filtering by:
    - Priority (High, Medium, Low)
    - Status (completed, pending)
- Filtering should be cumulative if multiple filters are applied.

### Acceptance Criteria
- Tasks can be listed with a specific priority filter (e.g., `list --priority High`).
- Tasks can be listed with a specific status filter (e.g., `list --status completed`).
- Tasks can be listed with combined filters (e.g., `list --priority Medium --status pending`).
- If no tasks match the filters, an appropriate message is displayed.

---

## 3. Sort Tasks

### Goal
Provide options to sort the task list for better readability and organization.

### Requirements
- The `list` command should support sorting by:
    - Title (alphabetically)
    - Priority (e.g., Low to High, or High to Low)
    - Completion Status (e.g., pending first, then completed, or vice versa)
- Sorting should be configurable via command-line arguments (e.g., `--sort title`, `--sort priority`, `--sort completed`).
- An option for reverse sorting should be available (e.g., `--reverse`).

### Acceptance Criteria
- Tasks can be listed sorted by title alphabetically (ascending/descending).
- Tasks can be listed sorted by priority (e.g., Low to High, High to Low).
- Tasks can be listed sorted by completion status (e.g., pending first, then completed).
- The sorting order can be reversed using the `--reverse` flag.
- Default sort order is by title (alphabetical, ascending).
