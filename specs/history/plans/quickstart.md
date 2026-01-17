# CLI Todo Application - Quickstart Guide

## Prerequisites
- Python 3.13 or higher installed on your system
- Command line access (Terminal on macOS/Linux, Command Prompt or PowerShell on Windows)

## Setup
1. Clone or download the repository to your local machine
2. Navigate to the project directory in your command line
3. Ensure you have the correct Python version by running:
   ```
   python --version
   ```

## Running the Application
1. From the project root directory, execute:
   ```
   python src/main.py
   ```
2. The application will display a welcome message and the main menu
3. Follow the on-screen prompts to interact with the application

## Basic Usage
1. **Add a Task**: Select option 1, then enter a title and description
2. **View Tasks**: Select option 2 to see all tasks with their status
3. **Update a Task**: Select option 3, enter the task ID, and provide new details
4. **Delete a Task**: Select option 4, enter the task ID, and confirm deletion
5. **Mark Task Status**: Select option 5, enter the task ID, and toggle completion status
6. **Exit**: Select option 6 to quit the application

## Important Notes
- All data is stored in memory only and will be lost when the application exits
- Task IDs are auto-assigned and increment with each new task
- Use Ctrl+C to exit the application at any time if needed