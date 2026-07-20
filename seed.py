"""Seed the database with realistic gym machine and exercise demo data.

Run this once to populate the app for client demos:
    python -m seed
    # or
    python seed.py
"""

import os
import sys

# Make sure the app package is importable when running as `python seed.py`
sys.path.insert(0, os.path.dirname(__file__))

from dotenv import load_dotenv

load_dotenv()

from app.database import SessionLocal, engine, Base
from app.models import Machine, Exercise
from app.utils.qr_generator import generate_qr

# Create tables if they don't exist yet
Base.metadata.create_all(bind=engine)

# ---------------------------------------------------------------------------
# Demo data — realistic machines with YouTube exercise videos
# ---------------------------------------------------------------------------
MACHINES = [
    {
        "name": "Leg Press",
        "slug": "leg-press-01",
        "zone": "Lower Body Area",
        "exercises": [
            {
                "title": "Standard Leg Press",
                "video_url": "https://www.youtube.com/watch?v=yZmx_Ac3880",
                "photo_url": "https://images.unsplash.com/photo-1534368786749-b63e05c90863?w=600&h=400&fit=crop",
                "description": "Sit on the machine with your back flat against the pad. Place feet shoulder-width apart on the platform. Lower the weight by bending your knees to 90 degrees, then push back to the starting position without locking your knees.",
                "sets_reps": "3 sets × 12 reps",
                "muscle_group": "Quadriceps, Glutes, Hamstrings",
                "difficulty": "Beginner",
                "safety_notes": "Never lock your knees at the top of the movement. Keep your lower back pressed firmly against the seat pad at all times. Start with a lighter weight to learn the movement pattern.",
            },
        ],
    },
    {
        "name": "Lat Pulldown",
        "slug": "lat-pulldown-01",
        "zone": "Upper Body Area",
        "exercises": [
            {
                "title": "Wide-Grip Lat Pulldown",
                "video_url": "https://www.youtube.com/watch?v=CAwf7n6Luuc",
                "photo_url": "https://images.unsplash.com/photo-1597452485669-2c7bb5fef90d?w=600&h=400&fit=crop",
                "description": "Grasp the bar with a wide overhand grip. Sit down and secure your thighs under the pads. Pull the bar down to your upper chest by driving your elbows down and back. Slowly return to the starting position with arms fully extended.",
                "sets_reps": "3 sets × 10 reps",
                "muscle_group": "Latissimus Dorsi, Biceps",
                "difficulty": "Beginner",
                "safety_notes": "Avoid pulling the bar behind your neck — this puts unnecessary stress on the shoulder joints. Control the weight on the way up; don't let it slam back.",
            },
            {
                "title": "Close-Grip Pulldown",
                "video_url": "https://www.youtube.com/watch?v=RBxwMqFRJkg",
                "photo_url": "https://images.unsplash.com/photo-1597452485669-2c7bb5fef90d?w=600&h=400&fit=crop",
                "description": "Attach a V-bar handle to the cable. Sit with thighs secured under the pad. Pull the handle down to your upper chest, squeezing your shoulder blades together. Slowly release back up.",
                "sets_reps": "3 sets × 12 reps",
                "muscle_group": "Latissimus Dorsi, Rhomboids, Biceps",
                "difficulty": "Intermediate",
                "safety_notes": "Keep your torso upright — avoid leaning too far back, which turns this into a rowing motion.",
            },
        ],
    },
    {
        "name": "Chest Press Machine",
        "slug": "chest-press-01",
        "zone": "Upper Body Area",
        "exercises": [
            {
                "title": "Seated Chest Press",
                "video_url": "https://www.youtube.com/watch?v=xUm0BiZCWlQ",
                "photo_url": "https://images.unsplash.com/photo-1571019614242-c5c5dee9f50b?w=600&h=400&fit=crop",
                "description": "Adjust the seat so the handles are at chest height. Grip the handles with palms facing down. Press forward until your arms are nearly straight (don't lock elbows), then slowly return to the starting position.",
                "sets_reps": "3 sets × 10 reps",
                "muscle_group": "Pectorals, Triceps, Anterior Deltoids",
                "difficulty": "Beginner",
                "safety_notes": "Adjust the seat height so your hands are level with your mid-chest. Don't arch your back off the pad during the press.",
            },
        ],
    },
    {
        "name": "Cable Crossover Machine",
        "slug": "cable-machine-01",
        "zone": "Functional Training Zone",
        "exercises": [
            {
                "title": "Cable Chest Fly",
                "video_url": "https://www.youtube.com/watch?v=WEM9FCIPlxQ",
                "photo_url": "https://images.unsplash.com/photo-1534438327276-14e5300c3a48?w=600&h=400&fit=crop",
                "description": "Set both pulleys to the highest position. Stand in the center with one foot slightly forward for balance. With a slight bend in your elbows, bring your hands together in front of your chest in a hugging motion. Slowly return to the starting position.",
                "sets_reps": "3 sets × 15 reps",
                "muscle_group": "Pectorals, Anterior Deltoids",
                "difficulty": "Intermediate",
                "safety_notes": "Use a weight that allows you to control the movement throughout the full range of motion. Avoid using momentum.",
            },
            {
                "title": "Cable Bicep Curl",
                "video_url": "https://www.youtube.com/watch?v=NFzTWp2qpiE",
                "photo_url": "https://images.unsplash.com/photo-1534438327276-14e5300c3a48?w=600&h=400&fit=crop",
                "description": "Attach a straight bar to the low pulley. Stand facing the machine, grip the bar with palms up, and curl it toward your shoulders while keeping your elbows pinned to your sides. Slowly lower back down.",
                "sets_reps": "3 sets × 12 reps",
                "muscle_group": "Biceps",
                "difficulty": "Beginner",
                "safety_notes": "Keep your elbows stationary at your sides. Don't swing your body to lift the weight.",
            },
        ],
    },
    {
        "name": "Smith Machine",
        "slug": "smith-machine-01",
        "zone": "Free Weights Area",
        "exercises": [
            {
                "title": "Smith Machine Squat",
                "video_url": "https://www.youtube.com/watch?v=IGFnPu_K8Zg",
                "photo_url": "https://images.unsplash.com/photo-1574680096145-d05b474e2155?w=600&h=400&fit=crop",
                "description": "Position the bar across your upper back (not on your neck). Stand with feet slightly in front of the bar, shoulder-width apart. Unhook the bar and squat down until your thighs are parallel to the floor, then drive back up.",
                "sets_reps": "4 sets × 10 reps",
                "muscle_group": "Quadriceps, Glutes, Hamstrings",
                "difficulty": "Intermediate",
                "safety_notes": "Place your feet slightly forward of the bar to protect your knees. Set the safety catches at an appropriate height in case you can't complete a rep. Always use the locking mechanism when racking the bar.",
            },
        ],
    },
    {
        "name": "Treadmill",
        "slug": "treadmill-01",
        "zone": "Cardio Floor",
        "exercises": [
            {
                "title": "Incline Walking for Fat Burn",
                "video_url": "https://www.youtube.com/watch?v=5pVBCKkAkK4",
                "photo_url": "https://images.unsplash.com/photo-1576678927484-cc907957088c?w=600&h=400&fit=crop",
                "description": "Set the treadmill to a 10-15% incline and walk at 3.0-3.5 mph. Keep your hands off the rails for maximum calorie burn and core engagement. Maintain an upright posture throughout.",
                "sets_reps": "20-30 minutes",
                "muscle_group": "Calves, Glutes, Cardiovascular",
                "difficulty": "Beginner",
                "safety_notes": "Always clip the emergency stop cord to your clothing. Start at a lower incline and speed, then gradually increase. Step onto the side rails before starting the belt.",
            },
            {
                "title": "Interval Sprint Training",
                "video_url": "https://www.youtube.com/watch?v=8oNLY2HVeyI",
                "photo_url": "https://images.unsplash.com/photo-1576678927484-cc907957088c?w=600&h=400&fit=crop",
                "description": "Warm up for 5 minutes at a comfortable pace. Then alternate between 30-second sprints (8-10 mph) and 60-second recovery walks (3.5 mph). Repeat for 8-10 rounds. Cool down for 5 minutes.",
                "sets_reps": "8-10 rounds (20-25 min total)",
                "muscle_group": "Full Body, Cardiovascular",
                "difficulty": "Advanced",
                "safety_notes": "This is high-intensity training — consult a trainer if you're new to exercise. Always use the emergency stop clip. Don't jump on/off a moving belt.",
            },
        ],
    },
]


def seed():
    db = SessionLocal()
    try:
        # Check if data already exists
        existing = db.query(Machine).count()
        if existing > 0:
            print(f"[!] Database already has {existing} machine(s). Skipping seed.")
            print("   To re-seed, delete gym.db first and run again.")
            return

        base_url = os.getenv("PUBLIC_BASE_URL", "http://localhost:8000")

        for machine_data in MACHINES:
            exercises_data = machine_data.pop("exercises")

            machine = Machine(**machine_data, is_active=True)
            db.add(machine)
            db.flush()  # get the machine.id

            # Generate QR code
            qr_path = generate_qr(f"{base_url}/m/{machine.slug}", machine.slug)
            machine.qr_code_path = qr_path

            for ex_data in exercises_data:
                exercise = Exercise(machine_id=machine.id, **ex_data)
                db.add(exercise)

            print(f"  [OK] {machine.name} ({len(exercises_data)} exercise(s), QR -> {qr_path})")

        db.commit()
        print(f"\n[DONE] Seeded {len(MACHINES)} machines successfully!")
        print(f"   Start the server:  uvicorn app.main:app --reload")
        print(f"   Then visit:        http://localhost:8000/")

    except Exception as e:
        db.rollback()
        print(f"[ERROR] Error seeding database: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed()
