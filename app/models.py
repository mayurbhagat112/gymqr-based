from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    func,
)
from sqlalchemy.orm import relationship

from .database import Base


class Machine(Base):
    """One physical gym machine. One QR code maps to one Machine.slug."""

    __tablename__ = "machines"

    id = Column(Integer, primary_key=True)
    name = Column(String(120), nullable=False)
    slug = Column(String(120), unique=True, nullable=False, index=True)
    zone = Column(String(120))  # e.g. "Free weights area", "Cardio floor"
    qr_code_path = Column(String(255))
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    exercises = relationship(
        "Exercise", back_populates="machine", cascade="all, delete-orphan"
    )

    def __str__(self):
        return self.name


class Exercise(Base):
    """One exercise demo shown on a machine's page. A machine can have several."""

    __tablename__ = "exercises"

    id = Column(Integer, primary_key=True)
    machine_id = Column(Integer, ForeignKey("machines.id"), nullable=False)

    title = Column(String(150), nullable=False)
    video_url = Column(String(500))  # hosted on Cloudinary/S3/etc, not stored locally
    photo_url = Column(String(500))
    description = Column(Text)
    sets_reps = Column(String(120))  # e.g. "3 sets x 12 reps"
    muscle_group = Column(String(120))
    difficulty = Column(String(50))
    safety_notes = Column(Text)

    machine = relationship("Machine", back_populates="exercises")

    def __str__(self):
        return self.title
