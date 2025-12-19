from fastapi import APIRouter, Form, Query
from fastapi.responses import HTMLResponse, RedirectResponse
from datetime import date

router = APIRouter()

# Mock todos: user -> list of tasks (dict)
mock_todos = {
    "admin": [
        {"task": "Finish report", "status": "Pending", "due": "2025-12-20"},
        {"task": "Call John", "status": "In Progress", "due": "2025-12-21"},
        {"task": "Buy milk", "status": "Completed", "due": "2025-12-18"}
    ],
    "user1": [
        {"task": "Do homework", "status": "Pending", "due": "2025-12-19"},
        {"task": "Clean room", "status": "In Progress", "due": "2025-12-22"}
    ]
}

@router.get("/todo", response_class=HTMLResponse)
def todo_page(user: str = Query("admin"), filter_text: str = Query("")):
    todos = mock_todos.get(user, [])
    if filter_text:
        todos = [t for t in todos if filter_text.lower() in t["task"].lower()]

    rows = ""
    for idx, item in enumerate(todos, 1):
        task, status, due = item["task"], item["status"], item["due"]

        # เพิ่มสีตามสถานะ
        status_color = {
            "Pending": "bg-yellow-200 text-yellow-800",
            "In Progress": "bg-blue-200 text-blue-800",
            "Completed": "bg-green-200 text-green-800"
        }.get(status, "bg-gray-200 text-gray-800")

        rows += f"""
        <tr class="border-b hover:bg-gray-50">
            <td class="px-4 py-2 text-center">{idx}</td>
            <td class="px-4 py-2">{task}</td>
            <td class="px-4 py-2"><span class="px-2 py-1 rounded-full text-sm font-semibold {status_color}">{status}</span></td>
            <td class="px-4 py-2">{due}</td>
            <td class="px-4 py-2 flex gap-2 justify-center">
                <a href="/todo/edit?user={user}&task={task}" class="bg-blue-500 text-white px-3 py-1 rounded hover:bg-blue-600 transition">Edit</a>
                <a href="/todo/delete?user={user}&task={task}" class="bg-red-500 text-white px-3 py-1 rounded hover:bg-red-600 transition">Delete</a>
                <a href="/todo/status?user={user}&task={task}" class="bg-indigo-500 text-white px-3 py-1 rounded hover:bg-indigo-600 transition">Change Status</a>
            </td>
        </tr>
        """

    return f"""
    <html>
    <head>
        <script src="https://cdn.tailwindcss.com"></script>
        <title>{user}'s Todo</title>
    </head>
    <body class="bg-gradient-to-r from-purple-100 via-pink-100 to-yellow-100 min-h-screen flex flex-col items-center p-10">
        <h1 class="text-4xl font-bold mb-8 text-gray-800">{user}'s Todo List</h1>

        <!-- Add & Filter Form -->
        <div class="flex flex-col md:flex-row gap-4 mb-8 w-full max-w-4xl">
            <form method="post" action="/todo/add" class="flex flex-col md:flex-row gap-2 flex-1">
                <input type="hidden" name="user" value="{user}">
                <input type="text" name="task" placeholder="New task" class="p-3 border rounded-lg flex-1 focus:outline-none focus:ring-2 focus:ring-indigo-400" required>
                <input type="date" name="due" class="p-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-indigo-400" required>
                <select name="status" class="p-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-indigo-400">
                    <option value="Pending">Pending</option>
                    <option value="In Progress">In Progress</option>
                    <option value="Completed">Completed</option>
                </select>
                <button class="bg-green-500 text-white px-5 py-3 rounded-lg hover:bg-green-600 transition font-semibold">Add Task</button>
            </form>

            <form method="get" action="/todo" class="flex gap-2">
                <input type="hidden" name="user" value="{user}">
                <input type="text" name="filter_text" placeholder="Filter task" class="p-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-indigo-400" value="{filter_text}">
                <button class="bg-gray-500 text-white px-5 py-3 rounded-lg hover:bg-gray-600 transition font-semibold">Filter</button>
            </form>
        </div>

        <!-- Todo Table -->
        <div class="overflow-x-auto w-full max-w-4xl rounded-lg shadow-lg">
            <table class="min-w-full bg-white rounded-lg">
                <thead class="bg-gray-200">
                    <tr>
                        <th class="px-4 py-3 text-center">#</th>
                        <th class="px-4 py-3 text-left">Task</th>
                        <th class="px-4 py-3 text-left">Status</th>
                        <th class="px-4 py-3 text-left">Due Date</th>
                        <th class="px-4 py-3 text-center">Actions</th>
                    </tr>
                </thead>
                <tbody>
                    {rows if rows else '<tr><td colspan="5" class="px-4 py-4 text-center text-gray-500">No tasks found</td></tr>'}
                </tbody>
            </table>
        </div>

        <a href="/login" class="mt-8 bg-red-500 text-white px-6 py-3 rounded-lg hover:bg-red-600 transition font-semibold">Logout</a>
    </body>
    </html>
    """


# Add task
@router.post("/todo/add")
def add_task(user: str = Form(...), task: str = Form(...), status: str = Form(...), due: str = Form(...)):
    if user not in mock_todos:
        mock_todos[user] = []
    mock_todos[user].append({"task": task, "status": status, "due": due})
    return RedirectResponse(url=f"/todo?user={user}", status_code=303)

# Delete task
@router.get("/todo/delete")
def delete_task(user: str = Query(...), task: str = Query(...)):
    if user in mock_todos:
        mock_todos[user] = [t for t in mock_todos[user] if t["task"] != task]
    return RedirectResponse(url=f"/todo?user={user}", status_code=303)

# Edit task page
@router.get("/todo/edit", response_class=HTMLResponse)
def edit_page(user: str = Query(...), task: str = Query(...)):
    todo_item = next((t for t in mock_todos[user] if t["task"] == task), None)
    if not todo_item:
        return RedirectResponse(url=f"/todo?user={user}", status_code=303)

    return f"""
    <html>
    <head>
        <script src="https://cdn.tailwindcss.com"></script>
        <title>Edit Task</title>
    </head>
    <body class="bg-gray-100 flex items-center justify-center h-screen">
        <form method="post" action="/todo/edit" class="bg-white p-10 rounded-lg shadow-md flex flex-col gap-4">
            <input type="hidden" name="user" value="{user}">
            <input type="hidden" name="old_task" value="{task}">
            <input type="text" name="new_task" value="{todo_item['task']}" class="p-2 border rounded" required>
            <input type="date" name="due" value="{todo_item['due']}" class="p-2 border rounded" required>
            <select name="status" class="p-2 border rounded">
                <option value="Pending" {"selected" if todo_item["status"]=="Pending" else ""}>Pending</option>
                <option value="In Progress" {"selected" if todo_item["status"]=="In Progress" else ""}>In Progress</option>
                <option value="Completed" {"selected" if todo_item["status"]=="Completed" else ""}>Completed</option>
            </select>
            <div class="flex gap-2">
                <button type="submit" class="bg-blue-500 text-white py-2 px-4 rounded hover:bg-blue-600">Save</button>
                <a href="/todo?user={user}" class="bg-gray-500 text-white py-2 px-4 rounded hover:bg-gray-600">Cancel</a>
            </div>
        </form>
    </body>
    </html>
    """

# Edit task (POST)
@router.post("/todo/edit")
def edit_task(user: str = Form(...), old_task: str = Form(...), new_task: str = Form(...), status: str = Form(...), due: str = Form(...)):
    for t in mock_todos.get(user, []):
        if t["task"] == old_task:
            t["task"] = new_task
            t["status"] = status
            t["due"] = due
            break
    return RedirectResponse(url=f"/todo?user={user}", status_code=303)

# Change status quickly (Cycle Pending -> In Progress -> Completed)
@router.get("/todo/status")
def change_status(user: str = Query(...), task: str = Query(...)):
    for t in mock_todos.get(user, []):
        if t["task"] == task:
            if t["status"] == "Pending":
                t["status"] = "In Progress"
            elif t["status"] == "In Progress":
                t["status"] = "Completed"
            else:
                t["status"] = "Pending"
            break
    return RedirectResponse(url=f"/todo?user={user}", status_code=303)
