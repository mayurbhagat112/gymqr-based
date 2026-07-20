import os

from sqladmin import ModelView
from sqladmin.authentication import AuthenticationBackend
from starlette.requests import Request

from .models import Exercise, Machine


class MachineAdmin(ModelView, model=Machine):
    name = "Machine"
    name_plural = "Machines"
    icon = "fa-solid fa-dumbbell"
    column_list = [Machine.id, Machine.name, Machine.slug, Machine.zone, Machine.is_active]
    form_columns = [Machine.name, Machine.slug, Machine.zone, Machine.is_active]


class ExerciseAdmin(ModelView, model=Exercise):
    name = "Exercise"
    name_plural = "Exercises"
    icon = "fa-solid fa-video"
    column_list = [Exercise.id, Exercise.title, Exercise.machine, Exercise.muscle_group]
    form_columns = [
        Exercise.machine,
        Exercise.title,
        Exercise.video_url,
        Exercise.photo_url,
        Exercise.description,
        Exercise.sets_reps,
        Exercise.muscle_group,
        Exercise.difficulty,
        Exercise.safety_notes,
    ]


class AdminAuth(AuthenticationBackend):
    """Minimal username/password gate for the admin panel.

    Good enough for a single-gym MVP. Swap for proper user accounts +
    hashed passwords if more than one staff member needs a login, or if
    this is managing more than one gym location.
    """

    async def login(self, request: Request) -> bool:
        form = await request.form()
        username, password = form["username"], form["password"]
        if username == os.getenv("ADMIN_USERNAME", "admin") and password == os.getenv(
            "ADMIN_PASSWORD", "change-this-password"
        ):
            request.session.update({"authenticated": True})
            return True
        return False

    async def logout(self, request: Request) -> bool:
        request.session.clear()
        return True

    async def authenticate(self, request: Request) -> bool:
        return request.session.get("authenticated", False)
