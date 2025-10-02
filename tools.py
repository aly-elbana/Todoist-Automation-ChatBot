from langchain.tools import tool
from todoist_api_python.api import TodoistAPI
from dotenv import load_dotenv
import os

load_dotenv()

todoist_api_key = os.getenv("TODOIST_API_KEY")

if not todoist_api_key:
    raise ValueError("❌ Missing API keys! Please check .env file.")

todoist = TodoistAPI(todoist_api_key)

is_running = True


@tool
def add_task(task: str, dead_line: str = None, desc: str = None, prior: int = 1):
    """
    Add a new task to the user's Todoist account.

    Args:
        task (str): The main title/content of the task. This is required.
        dead_line (str, optional): The due date/time for the task. Can be provided either as:
            - ISO 8601 format (e.g., "2025-08-20T14:30:00Z")
            - Natural language (e.g., "tomorrow 9am", "next Monday 2pm")
        desc (str, optional): A more detailed description for the task.
        prior (int, optional): The task's priority level, from 1 (lowest) to 4 (highest).
            If the user gives an invalid number, default back to priority 1.

    Behavior:
        - Creates a new task in Todoist.
        - Always confirm the task’s addition with its title and due date.
        - If an error occurs (e.g., invalid parameters, API issue), return an error response.

    Returns:
        dict: A structured response with status, action name, task details, and due date if available.
    """

    try:
        if prior not in [1, 2, 3, 4]:
            prior = 1  # default priority

        new_task = todoist.add_task(
            content=task,
            description=desc,
            due_string=dead_line,
            priority=prior
        )
        return {
            "status": "success",
            "action": "add_task",
            "task": new_task.content,
            "due": str(new_task.due) if new_task.due else None
        }
    except Exception as e:
        return {"status": "error", "action": "add_task", "message": str(e)}

@tool
def delete_task(task_identifier: str):
    """
    Delete an existing task from Todoist.

    Args:
        task_identifier (str): Can be either:
            - The unique task ID.
            - The exact task name/content (case-insensitive).

    Behavior:
        - Searches the active task list for a match.
        - Deletes the first matching task by ID or name.
        - If multiple tasks share the same name, clarify with the user before deleting.
        - If no matching task is found, return a not_found status.

    Returns:
        dict: A structured response indicating success, error, or empty state.
    """

    try:
        tasks_object = todoist.get_tasks()
        if not tasks_object:
            return {"status": "empty", "action": "delete_task"}

        for tasks in tasks_object:
            for task in tasks:
                if task.id == task_identifier or task.content.lower() == task_identifier.lower():
                    todoist.delete_task(task_id=task.id)
                    return {
                        "status": "success",
                        "action": "delete_task",
                        "task": task.content,
                        "id": task.id
                    }

        return {"status": "not_found", "action": "delete_task", "task": task_identifier}
    except Exception as e:
        return {"status": "error", "action": "delete_task", "message": str(e)}

@tool
def complete_task(task_identifier: str):
    """
    Mark a task as completed in Todoist.

    Args:
        task_identifier (str): Can be either:
            - The unique task ID.
            - The exact task name/content (case-insensitive).

    Behavior:
        - Finds the requested task in the list of active tasks.
        - Marks it as completed.
        - If no match is found, return a not_found status.
        - If there are no active tasks, return an empty state.

    Returns:
        dict: A structured response with status and completed task details.
    """

    try:
        tasks_object = todoist.get_tasks()
        if not tasks_object:
            return {"status": "empty", "action": "complete_task"}

        for tasks in tasks_object:
            for task in tasks:
                if task.id == task_identifier or task.content.lower() == task_identifier.lower():
                    todoist.complete_task(task_id=task.id)
                    return {
                        "status": "success",
                        "action": "complete_task",
                        "task": task.content,
                        "id": task.id
                    }

        return {"status": "not_found", "action": "complete_task", "task": task_identifier}
    except Exception as e:
        return {"status": "error", "action": "complete_task", "message": str(e)}

@tool
def show_tasks():
    """
    Display all active Todoist tasks in a structured list.

    Behavior:
        - Retrieves all tasks currently active in the user’s account.
        - For each task, returns:
            - Task ID
            - Task content/title
            - Due date (if any)
        - If no tasks exist, returns an empty state.

    Use case:
        - Helps the assistant (and user) know available task IDs and names.
        - Makes it easier to later complete/delete tasks without confusion.

    Returns:
        dict: A structured response containing a list of tasks with details.
    """
    try:
        tasks_object = todoist.get_tasks()
        if not tasks_object:
            return {"status": "empty", "action": "show_tasks"}

        returned_tasks = []
        for tasks in tasks_object:
            for task in tasks:
                returned_tasks.append({
                    "id": task.id,
                    "content": task.content,
                    "due": str(task.due) if task.due else None
                })

        return {"status": "success", "action": "show_tasks", "tasks": returned_tasks}

    except Exception as e:
        return {"status": "error", "action": "show_tasks", "message": str(e)}

@tool
def close_chat():
    """
    Gracefully end the session.

    Behavior:
        - Changes the running flag so the main loop stops.
        - Sends a friendly goodbye message.
        - Should only be called if the user explicitly requests to exit
          (e.g., by typing 'exit', 'quit', 'stop', 'end session').

    Returns:
        dict: A structured response with a closing message.
    """
    global is_running
    is_running = False
    return {"status": "closed", "action": "close_chat", "message": "See you soon 👋"}