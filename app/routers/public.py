from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session, joinedload

from ..database import get_db
from ..models import Machine

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/")
def home(request: Request, db: Session = Depends(get_db)):
    """Fallback directory page for members without a QR code handy."""
    machines = (
        db.query(Machine)
        .options(joinedload(Machine.exercises))
        .filter(Machine.is_active == True)  # noqa: E712
        .order_by(Machine.name)
        .all()
    )
    return templates.TemplateResponse("home.html", {"request": request, "machines": machines})


@router.get("/m/{slug}")
def machine_detail(slug: str, request: Request, db: Session = Depends(get_db)):
    """This is the page that opens when a member scans the QR code on a machine."""
    machine = (
        db.query(Machine)
        .options(joinedload(Machine.exercises))
        .filter(Machine.slug == slug, Machine.is_active == True)  # noqa: E712
        .first()
    )
    if not machine:
        raise HTTPException(status_code=404, detail="Machine not found")
    return templates.TemplateResponse(
        "machine_detail.html", {"request": request, "machine": machine}
    )
