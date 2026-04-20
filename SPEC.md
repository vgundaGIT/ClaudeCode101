# App Spec: Task Manager API

## Goal
A simple REST API for managing tasks (a to-do list backend).

## Endpoints
1. GET /tasks — return all tasks
2. POST /tasks — create a new task (body: { "title": string })
3. GET /tasks/{id} — get a single task by ID
4. PUT /tasks/{id} — update a task's completed status (body: { "completed": bool })
5. DELETE /tasks/{id} — delete a task

## Data Model
A Task has:
- id (int, auto-generated)
- title (string, required)
- completed (bool, default false)
- created_at (datetime)

## Requirements
- Store tasks in memory (no database needed for now)
- Return proper HTTP status codes
- Include input validation