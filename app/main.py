import os

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from sqladmin import Admin
from starlette.middleware.sessions import SessionMiddleware

from .admin import AdminAuth, ExerciseAdmin, MachineAdmin
from .database import Base, engine
from .routers import public
from .routers import qr as qr_router

load_dotenv()

# Creates tables on first run. For anything beyond an MVP, swap this for
# Alembic migrations so schema changes are tracked and reversible.
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Gym QR Exercise Guide")

# Required by sqladmin's session-based auth backend
app.add_middleware(SessionMiddleware, secret_key=os.getenv("SECRET_KEY", "dev-secret-change-me"))

app.mount("/static", StaticFiles(directory="app/static"), name="static")

# /admin -> CMS for gym staff to manage machines and exercises
admin = Admin(app, engine, authentication_backend=AdminAuth(secret_key=os.getenv("SECRET_KEY", "dev-secret-change-me")))
admin.add_view(MachineAdmin)
admin.add_view(ExerciseAdmin)

app.include_router(public.router)
app.include_router(qr_router.router)
