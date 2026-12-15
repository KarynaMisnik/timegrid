# TimeGrid — Requirements

## 1. Project Overview

TimeGrid is a Linux desktop application for personal time management. It provides a visual weekly timetable where users can organize daily activities, plan ahead and divide working sessions into smaller, optional steps.

The application follows the principles of a traditional paper planner while providing digital editing and local persistence.

## 2. Design Principles

- Timetable-first interface.
- Minimalism and simplicity.
- Details visible on demand.
- Manual control over task completion.
- Offline functionality.
- Linux-first development.

## 3. Functional Requirements

### 3.1. Timetable

- Display a weekly timetable from Monday to Sunday.
- Display hours from 07:00 to 23:00 by default.
- Allow users to configure visible hours.
- Open the current week on application startup.
- Support navigation between past and future weeks.
- Allow users to return to the current week.
- Allow users to jump to a selected date.

### 3.2. Main Tasks

- Create tasks by clicking an available timetable slot.
- Assign a default duration of 60 minutes.
- Allow users to modify start and end times.
- Support scheduling in 15-minute intervals.
- Support tasks spanning multiple hours.
- Prevent overlapping tasks.
- Allow users to edit and delete tasks.
- Allow users to manually mark tasks as completed or incomplete.

### 3.3. Subtasks

- Allow users to add optional subtasks to main tasks.
- Allow users to edit and delete subtasks.
- Allow users to manually mark subtasks as completed or incomplete.
- Subtasks do not have individual time frames.
- Main task and subtask completion are independent.

### 3.4. Notes

- Allow users to add optional text notes to main tasks.
- Allow users to edit and remove notes.

### 3.5. Task Expansion

- Display only the task title in its collapsed state.
- Expand tasks inline within the timetable.
- Display subtasks and notes in the expanded state.
- Allow only one expanded task at a time.
- Automatically collapse the previously expanded task when another task is selected.

### 3.6. Data Persistence

- Store application data locally.
- Preserve data between application sessions.
- Support planning ahead without a fixed date limit.
- Preserve historical data without automatic deletion.

## 4. Non-Functional Requirements

- Run as a Linux desktop application.
- Operate without an internet connection.
- Provide a responsive and lightweight interface.
- Maintain a clear and modular codebase.
- Protect user data from unintended loss.
- Support testing on different Linux distributions.

## 5. Outside the MVP Scope

- Recurring tasks.
- Task duplication.
- Weekly templates.
- Drag-and-drop.
- Notifications and reminders.
- Productivity statistics.
- Cloud synchronization.
- User accounts.
- Automatic historical data cleanup.
- Dedicated monthly timetable view.
