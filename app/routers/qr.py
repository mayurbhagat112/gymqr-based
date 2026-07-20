import os

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Machine
from ..utils.qr_generator import generate_qr

router = APIRouter(prefix="/qr", tags=["qr"])


@router.post("/generate/{machine_id}")
def generate_machine_qr(machine_id: int, db: Session = Depends(get_db)):
    """Creates (or regenerates) the QR PNG for a machine, pointing at its public page."""
    machine = db.query(Machine).filter(Machine.id == machine_id).first()
    if not machine:
        raise HTTPException(status_code=404, detail="Machine not found")

    # Auto-detect Render URL in production, fallback to local URL
    base_url = os.getenv("RENDER_EXTERNAL_URL", os.getenv("PUBLIC_BASE_URL", "http://localhost:8000"))
    path = generate_qr(f"{base_url}/m/{machine.slug}", machine.slug)
    machine.qr_code_path = path
    db.commit()
    return {"machine": machine.slug, "qr_code_path": path}


@router.get("/download/{machine_id}")
def download_qr(machine_id: int, db: Session = Depends(get_db)):
    """Lets staff download a print-ready PNG for a specific machine's QR code."""
    machine = db.query(Machine).filter(Machine.id == machine_id).first()
    if not machine or not machine.qr_code_path:
        raise HTTPException(status_code=404, detail="QR code not generated yet")
    return FileResponse(
        machine.qr_code_path, media_type="image/png", filename=f"{machine.slug}.png"
    )
