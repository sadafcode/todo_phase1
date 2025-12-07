# 📝 Todo CLI Application — Spec-Driven Development Blueprint

This README is the **source of truth** for the Todo CLI application.  
It provides a complete roadmap for feature levels, specifications, tasks, and implementation rules so that **CLI agents (Claude Code + Spec-Kit Plus)** can automatically generate specs and plan development.

---

# ============================================================
# 📌 PROJECT DEVELOPMENT LEVELS (MASTER ROADMAP)
# ============================================================

This project is divided into **three development levels**:

- **Beginner (Level 1)** — Core essentials  
- **Intermediate (Level 2)** — Search, filter, priorities  
- **Advanced (Level 3)** — Recurring tasks, due dates, reminders  

Each level must generate:

- Specification files /sp.specify
- plan files  /sp.plan
- Task files /sp.task
- Implementation steps /sp.implement 
- Updated specs saved in `/specs-history`  

---

# ------------------------------------------------------------
# 🟢 LEVEL 1 — BEGINNER (CORE ESSENTIALS)
# ------------------------------------------------------------

### 🎯 Goal  
Implement the 5 essential features of a basic todo system.

### 📦 Features To Implement
1. **Add Task** (title, description)
2. **Delete Task** (by ID)
3. **Update Task** (title/description)
4. **View Task List** (show completed/pending)
5. **Mark Complete / Incomplete** (toggle status) - (Implemented)

### 📂 Data Model (Level 1)
- Stored in memory  
- Python list or dictionary  
- Fields per task:
  - id  
  - title  
  - description  
  - completed (True/False)

### ✔ Definition of Done
- Working CLI interface  
- All 5 operations functional  
- All Level 1 specs stored in `/specs-history`  
- Clean code structure under `/src` 

---

# ------------------------------------------------------------
# 🟡 LEVEL 2 — INTERMEDIATE (USABILITY & ORGANIZATION)
# ------------------------------------------------------------

### 🎯 Goal  
Improve usability and add organization tools.

### 📦 Features
1. **Priorities** — High/Medium/Low  
2. **Tags/Categories** — Work, Home, Study  
3. **Search Tasks** — by keyword  
4. **Filter Tasks** — by priority, tag, status  
5. **Sort Tasks** — alphabetically, priority, due date

### ✔ Definition of Done
- CLI updated with search, filter, sort options  
- Model expanded with priority + tags  
- Specs updated and versioned in `/specs-history`  

---

# ------------------------------------------------------------
# 🔵 LEVEL 3 — ADVANCED (SMART FEATURES)
# ------------------------------------------------------------

### 🎯 Goal  
Add automation and time-based task handling.

### 📦 Features
1. **Recurring Tasks**  
   - Daily, weekly, monthly  
2. **Due Dates**  
   - Date/time fields  
3. **Reminders & Notifications**  
   - Console or system notifications  

### ✔ Definition of Done
- Recurring tasks regenerate correctly  
- Due dates visible in list view  
- Reminders functional  
- Specs updated and stored  

---

# ============================================================
# 📁 FINAL PROJECT STRUCTURE (MANDATORY)
# ============================================================

The following structure **must exist** in the final project.  
Agents must create and maintain this structure exactly as shown.

```plaintext
.
├── README.md
├── CLAUDE.md
├── constitution
├── specs-history/
│   ├── level-1-add-task.md
│   ├── level-1-delete-task.md
│   ├── level-1-update-task.md
│   ├── level-1-view-tasks.md
│   ├── level-1-complete-task.md
│   ├── level-2-priorities-tags.md
│   ├── level-2-search-filter-sort.md
│   ├── level-3-recurring-tasks.md
│   ├── level-3-due-dates.md
│   └── level-3-reminders.md
└── src/
    ├── main.py
    ├── task.py
    ├── task_manager.py
    └── utils/

# Beautiful Rich UI Upgrade for My Python Console Todo App

**Goal:** Keep 100% of your existing features and logic (basic + intermediate + advanced levels already implemented).  
Only replace the old prints and menus with this stunning, modern Rich-based interface.

## Exact Final UI (Must Look Exactly Like This)

### Main Menu
╔════════════════════════════════════════════════════════════╗
║                  MY TODO APP v2.0                          ║
╚════════════════════════════════════════════════════════════╝
[1] Add new task          [5] Search tasks          [9] Settings
[2] View all tasks        [6] Filter tasks
[3] Edit task             [7] Sort tasks
[4] Delete task           [8] Toggle complete            [0] Exit
➜ Choose an option:


### Task List View
╔══════════════════════════════════════════════════════════════════════════╗
║                          ALL TASKS (42)                                   ║
╚══════════════════════════════════════════════════════════════════════════╝
ID │ Status       │ Priority     │ Due Date           │ Task                             │ Tags
───┼──────────────┼──────────────┼────────────────────┼──────────────────────────────────┼──────────────────────────
1 │ Done      │ High      │ 2025-12-07 14:00   │ Finish Rich UI upgrade           │ #coding #project
2 │ Open       │ Medium    │ Tomorrow           │ Grocery shopping                 │ #home
3 │ Open       │ Low       │                    │ Read Python book                 │ #learning
4 │ Done      │ High      │ OVERDUE         │ Submit report (late!)            │ #work #urgent
5 │ Open       │ Medium    │ 2025-12-15         │ Weekly team meeting (recurring)  │ #work #recurring
Showing 1–20 of 42
Commands → [bold]q[/] back │ [bold]Enter ID[/] edit │ [bold]d ID[/] delete │ [bold]space ID[/] toggle done


## Required Rich Styles & Colors (Exactly)

```python
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box
import os

console = Console()

# Clear screen
def clear(): os.system('cls' if os.name == 'nt' else 'clear')

# Main menu header
console.print(Panel("[bold magenta]MY TODO APP v2.0[/]", style="bold blue", box=box.ROUNDED))

# Task table
table = Table(box=box.ROUNDED, show_lines=True, title=f"[bold cyan]ALL TASKS ({len(tasks)})[/]")
table.add_column("ID", style="cyan", width=4)
table.add_column("Status", width=12)
table.add_column("Priority", width=12)
table.add_column("Due Date", width=20)
table.add_column("Task", style="white")
table.add_column("Tags", style="dim")

# Status symbols
status = "Done" if task.completed else "Open"

# Colors
priority_style = {"High": "[bold red]High[/]", "Medium": "[yellow]Medium[/]", "Low": "[green]Low[/]"}
overdue_style = "[bold red]OVERDUE[/]" if overdue else due_str

Rules to Follow

Use only the Rich library
Always clear screen before showing new page
Use box.ROUNDED everywhere
Completed = bright green checkmark, Open = dim circle
Overdue dates = bold red
Show "(recurring)" for recurring tasks
Keep the bottom command bar always visible
All current features stay exactly the same — only the look changes

Please refactor my existing todo app to use this exact beautiful Rich UI.
Everything else (saving, recurring tasks, filters, search, etc.) must remain unchanged.




