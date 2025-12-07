# Todo CLI Application

A powerful and user-friendly command-line interface (CLI) for managing your daily tasks. Built with Python and the `rich` library for a beautiful and interactive experience.

## Features

This application is packed with features to help you stay organized and productive, organized into development levels:

### 🟢 Level 1 — Beginner (Core Essentials)
These features provide the fundamental functionality of a todo list.
- **Add Tasks:** Create new tasks with a title and description.
- **Update Tasks:** Modify existing tasks.
- **Delete Tasks:** Remove tasks you no longer need.
- **View Task List:** Display all your tasks in a clear, tabular format.
- **Mark Complete / Incomplete:** Toggle the completion status of your tasks.

### 🟡 Level 2 — Intermediate (Usability & Organization)
These features enhance the usability and organization of your todo list.
- **Priorities:** Assign High, Medium, or Low priority to your tasks.
- **Tags/Categories:** Categorize your tasks with custom tags (e.g., "work", "home", "shopping").
- **Search Tasks:** Find tasks quickly by searching keywords in their title or description.
- **Filter Tasks:** Narrow down your task list by status (completed/pending), priority, or tags.
- **Sort Tasks:** Organize your tasks by title, priority, due date, or completion status.

### 🔵 Level 3 — Advanced (Smart Features)
These features add automation and time-based task handling.
- **Due Dates:** Set specific deadlines for your tasks.
- **Recurring Tasks:** Define tasks that automatically reappear on a daily, weekly, or monthly basis after completion.
- **Reminders & Notifications:** Get automatic reminders for tasks that are due soon when you start the application.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/sadafcode/todo_phase1.git
    cd todo_phase1
    ```

2.  **Install dependencies:**
    This project uses the `rich` library. You can install it using `pip`:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

To run the application, simply execute the `main.py` script:
```bash
python src/main.py
```
You will be greeted with an interactive menu to manage your tasks.

## Technologies Used

- **Python:** The core programming language.
- **Rich:** A Python library for rich text and beautiful formatting in the terminal.
