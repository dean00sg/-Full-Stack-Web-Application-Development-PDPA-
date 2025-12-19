from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from database import engine, Base
import models
from routers import user, todo

# สร้างตาราง database
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Todo App")

# Include router
app.include_router(user.router)
app.include_router(todo.router)

# เปิดเว็บแล้ว redirect ไป /login
@app.get("/")
def root():
    return RedirectResponse(url="/login")
