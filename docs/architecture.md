# TimeGrid — Architecture

## 1. Technology Stack

| Component                       | Technology                       |
| ------------------------------- | -------------------------------- |
| Programming language            | Python 3                         |
| GUI toolkit                     | GTK 4                            |
| Language bindings               | PyGObject                        |
| Database                        | SQLite                           |
| Database access                 | Python sqlite3                   |
| UI styling                      | GTK CSS                          |
| Configuration                   | XDG Base Directory Specification |
| Testing                         | pytest                           |
| Version control                 | Git and GitHub                   |
| Primary development environment | Ubuntu                           |
| Secondary testing environment   | Arch Linux                       |
| Planned distribution            | Debian package and Flatpak       |

## 2. Application Architecture

TimeGrid is a standalone desktop application. It does not require a separate backend server, web API or network connection.

The application is divided into four logical layers:

### Presentation Layer

Responsible for:

- Application windows.
- Weekly timetable.
- User interactions.
- Task expansion.
- Input forms.
- Visual styling.

### Service Layer

Responsible for:

- Task management.
- Scheduling validation.
- Overlap detection.
- Subtask management.
- Application business rules.

### Data Access Layer

Responsible for:

- Database connections.
- SQL queries.
- CRUD operations.
- Data persistence.

### Model Layer

Responsible for:

- Main task entities.
- Subtask entities.
- Application data structures.

## 3. Data Model

### Task

- ID
- Title
- Date
- Start time
- End time
- Completion status
- Notes

### Subtask

- ID
- Task ID
- Title
- Completion status

### Relationships

One main task can contain zero or more subtasks.

Each subtask belongs to exactly one main task.

## 4. Architectural Decisions

- Use GTK 4 to provide Linux desktop integration.
- Use Python to reduce implementation complexity.
- Use SQLite as an embedded local database.
- Use direct SQL instead of an ORM.
- Separate presentation, business logic and data access.
- Follow XDG standards for application data and configuration.
- Avoid unnecessary external dependencies.
- Load only the data required for the currently displayed week.

## 5. Linux Development Objectives

The project also serves as a practical introduction to Linux desktop development.

Topics to explore during development:

- Package management.
- Shared libraries and dependencies.
- Processes and event loops.
- GTK signals and callbacks.
- Filesystem structure and permissions.
- XDG directory standards.
- Desktop entry files.
- Wayland and X11.
- Linux debugging tools.
- Debian packaging.
- Flatpak and application sandboxing.
- Cross-distribution compatibility.
