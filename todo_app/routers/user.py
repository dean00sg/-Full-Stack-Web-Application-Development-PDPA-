from fastapi import APIRouter, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from auth import hash_password, verify_password

router = APIRouter()

# Mock data
mock_users = {
    "admin": hash_password("1234"),
    "user1": hash_password("abcd")
}

@router.get("/login", response_class=HTMLResponse)
def login_page(error: str = ""):
    error_html = f"""
        <div class="bg-red-100 text-red-700 p-2 rounded mb-4 text-center">{error}</div>
    """ if error else ""

    return f"""
    <html>
    <head>
        <script src="https://cdn.tailwindcss.com"></script>
        <title>Login</title>
    </head>
    <body class="bg-gradient-to-r from-indigo-500 via-purple-500 to-pink-500 flex items-center justify-center min-h-screen">
        <div class="bg-white p-10 rounded-2xl shadow-2xl w-96">
            <h2 class="text-3xl font-bold mb-6 text-center text-gray-800">Welcome Back</h2>
            {error_html}
            <form action="/login" method="post" class="flex flex-col gap-4">
                <input type="text" name="username" placeholder="Username" class="p-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-indigo-400" required>
                <input type="password" name="password" placeholder="Password" class="p-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-indigo-400" required>
                <button type="submit" class="bg-indigo-500 text-white py-3 rounded-lg hover:bg-indigo-600 transition-colors duration-300 font-semibold">Login</button>
            </form>
            <p class="text-sm text-gray-500 mt-4 text-center">Don't have an account? <a href="#" class="text-indigo-500 hover:underline">Sign up</a></p>
        </div>
    </body>
    </html>
    """

@router.post("/login")
def login(username: str = Form(...), password: str = Form(...)):
    if username not in mock_users:
        return login_page(error="User not found")
    
    hashed = mock_users[username]
    if not verify_password(password, hashed):
        return login_page(error="Invalid password")
    
    # ถ้า login สำเร็จ redirect ไป /todo
    return RedirectResponse(url=f"/todo?user={username}", status_code=303)
