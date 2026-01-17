# CLI Todo Application - Data Model

## Task Entity

### Properties
- **id** (integer)
  - Type: int
  - Constraints: Positive integer, auto-incrementing
  - Required: Yes
  - Description: Unique identifier for each task

- **title** (string)
  - Type: str
  - Constraints: Non-empty string
  - Required: Yes
  - Description: Brief title of the task

- **description** (string)
  - Type: str
  - Constraints: Can be empty
  - Required: No
  - Description: Detailed description of the task

- **completed** (boolean)
  - Type: bool
  - Constraints: True or False
  - Required: Yes
  - Default Value: False
  - Description: Completion status of the task

### Validations
- Title must not be empty or consist only of whitespace
- ID must be unique within the application session
- ID must be a positive integer

### State Transitions
- completed: False → True (when marked complete)
- completed: True → False (when marked incomplete)

## Task Collection

### Container Type
- List of Task objects
- Maintains insertion order
- Allows duplicate operations (same title/description but different IDs)

### Operations Supported
- Add new task
- Retrieve task by ID
- Update task properties
- Delete task by ID
- List all tasks
- Mark completion status

## Relationships
- Individual Task objects are managed by the TodoApp class
- Each task has a unique ID within the application session
- No relationships between individual Task objects