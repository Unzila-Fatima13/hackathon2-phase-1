# CLI Todo Application

A simple command-line interface (CLI) todo application that manages tasks in-memory without any persistence.

## Features

- Add new tasks with title and description
- View/list all tasks with status indicators
- Update existing tasks (title/description)
- Delete tasks by ID
- Mark tasks as complete/incomplete
- Interactive menu system for easy navigation

## Requirements

- Python 3.13 or higher
- No external dependencies required

## Setup and Run

1. Clone or download the repository
2. Navigate to the project directory
3. Run the application using Python:

```bash
python src/main.py
```

## Usage

The application provides an interactive menu system:
1. Add Task - Create a new task with title and description
2. View/List Tasks - Display all tasks with their completion status
3. Update Task - Modify an existing task's title or description
4. Delete Task - Remove a task by its ID
5. Mark Task Complete/Incomplete - Toggle the completion status of a task
6. Exit - Quit the application

All data is stored in-memory only and will be lost when the application exits.

## Architecture

- Single entry point: `src/main.py`
- In-memory data storage only
- Built with Python standard library only
- Task structure includes: ID, title, description, and completion status