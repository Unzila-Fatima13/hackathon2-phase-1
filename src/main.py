

#!/usr/bin/env python3
"""
CLI Todo Application

A simple command-line interface todo application that manages tasks in-memory.
Features include adding, viewing, updating, deleting, and marking tasks as complete/incomplete.
"""

import sys
from typing import Dict, List, Optional


class Task:
    """Represents a single task with id, title, description, and completion status."""

    def __init__(self, task_id: int, title: str, description: str = ""):
        self.id = task_id
        self.title = title
        self.description = description
        self.completed = False

    def __str__(self):
        status = "[COMPLETED]" if self.completed else "[PENDING]"
        return f"{self.id}. {status} {self.title}\n   Description: {self.description}"


class TodoApp:
    """Main application class managing the todo list and user interaction."""

    def __init__(self):
        self.tasks: List[Task] = []
        self.next_id = 1

    def add_task(self):
        """Add a new task to the list."""
        print("\n--- Add New Task ---")
        title = input("Enter task title: ").strip()

        if not title:
            print("Error: Task title cannot be empty.")
            return

        description = input("Enter task description (optional): ").strip()
        task = Task(self.next_id, title, description)
        self.tasks.append(task)
        self.next_id += 1
        print(f"Task '{title}' added successfully with ID {task.id}.")

    def view_tasks(self):
        """Display all tasks with their status."""
        print("\n--- Task List ---")
        if not self.tasks:
            print("No tasks available.")
            return

        for task in self.tasks:
            print(task)

    def update_task(self):
        """Update an existing task's title or description."""
        print("\n--- Update Task ---")
        if not self.tasks:
            print("No tasks available to update.")
            return

        self.view_tasks()
        try:
            task_id = int(input("\nEnter the task ID to update: "))
        except ValueError:
            print("Error: Invalid task ID. Please enter a number.")
            return

        task = self.find_task_by_id(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found.")
            return

        print(f"\nUpdating task: {task.title}")
        new_title = input(f"Enter new title (current: '{task.title}', press Enter to keep current): ").strip()
        new_description = input(f"Enter new description (current: '{task.description}', press Enter to keep current): ").strip()

        if new_title:
            task.title = new_title
        if new_description:
            task.description = new_description

        print(f"Task {task_id} updated successfully.")

    def delete_task(self):
        """Delete a task by its ID."""
        print("\n--- Delete Task ---")
        if not self.tasks:
            print("No tasks available to delete.")
            return

        self.view_tasks()
        try:
            task_id = int(input("\nEnter the task ID to delete: "))
        except ValueError:
            print("Error: Invalid task ID. Please enter a number.")
            return

        task = self.find_task_by_id(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found.")
            return

        confirm = input(f"Are you sure you want to delete task '{task.title}'? (y/N): ").lower()
        if confirm == 'y':
            self.tasks.remove(task)
            print(f"Task {task_id} deleted successfully.")
        else:
            print("Deletion cancelled.")

    def mark_task_status(self):
        """Toggle task completion status."""
        print("\n--- Mark Task Complete/Incomplete ---")
        if not self.tasks:
            print("No tasks available.")
            return

        self.view_tasks()
        try:
            task_id = int(input("\nEnter the task ID to mark: "))
        except ValueError:
            print("Error: Invalid task ID. Please enter a number.")
            return

        task = self.find_task_by_id(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found.")
            return

        # Toggle the completion status
        task.completed = not task.completed
        status = "completed" if task.completed else "incomplete"
        print(f"Task {task_id} marked as {status}.")

    def find_task_by_id(self, task_id: int) -> Optional[Task]:
        """Find a task by its ID."""
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def display_menu(self):
        """Display the main menu."""
        print("\n" + "="*40)
        print("CLI Todo Application")
        print("="*40)
        print("1. Add Task")
        print("2. View/List Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete/Incomplete")
        print("6. Exit")
        print("-"*40)

    def get_user_choice(self) -> int:
        """Get and validate user menu choice."""
        try:
            choice = int(input("Enter your choice (1-6): "))
            if 1 <= choice <= 6:
                return choice
            else:
                print("Error: Please enter a number between 1 and 6.")
                return -1
        except ValueError:
            print("Error: Invalid input. Please enter a number.")
            return -1

    def run(self):
        """Main application loop."""
        print("Welcome to the CLI Todo Application!")
        print("All data is stored in-memory and will be lost when the program exits.")

        while True:
            try:
                self.display_menu()
                choice = self.get_user_choice()

                if choice == -1:
                    continue  # Invalid input, show menu again

                if choice == 1:
                    self.add_task()
                elif choice == 2:
                    self.view_tasks()
                elif choice == 3:
                    self.update_task()
                elif choice == 4:
                    self.delete_task()
                elif choice == 5:
                    self.mark_task_status()
                elif choice == 6:
                    print("\nGoodbye!")
                    break

                # Pause to let user see the result before showing the menu again
                input("\nPress Enter to continue...")

            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                break
            except EOFError:
                print("\n\nGoodbye!")
                break


def main():
    """Entry point for the application."""
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()