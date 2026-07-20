# Gym QR exercise guide (FastAPI)

Member scans the QR code on a machine → lands on a mobile page with a demo
video, photo, and instructions (including recommended sets/reps) for that
machine. Staff manage all content through `/admin`.

## Folder structure

```
gym-qr-app/
├── app/
│   ├── main.py              # FastAPI app: mounts static files, admin, routers
│   ├── database.py          # SQLAlchemy engine/session setup
│   ├── models.py            # Machine, Exercise models
│   ├── admin.py             # sqladmin CMS views + login for /admin
│   ├── routers/
│   │   ├── public.py        # "/" directory page, "/m/{slug}" QR landing page
│   │   └── qr.py            # generate/download QR PNGs
│   ├── utils/
│   │   └── qr_generator.py  # wraps the qrcode library
│   ├── templates/           # Jinja2, mobile-first, Tailwind via CDN
│   │   ├── base.html
│   │   ├── home.html
│   │   └── machine_detail.html
│   └── static/
│       ├── qr_codes/        # generated QR PNGs land here
│       ├── css/
│       └── uploads/         # optional local media (prefer Cloudinary/S3, see notes)
├── requirements.txt
└── .env.example
```

## Run it locally

```bash
python -m venv venv && source venv/bin/activate   # or venv\Scripts\activate on Windows
pip install -r requirements.txt
cp .env.example .env                               # then edit ADMIN_PASSWORD, SECRET_KEY
uvicorn app.main:app --reload
```

- Public site: http://localhost:8000/
- Admin CMS (add machines & exercises here): http://localhost:8000/admin
  - Login with `ADMIN_USERNAME` / `ADMIN_PASSWORD` from your `.env`

## Adding a machine end to end

1. Go to `/admin` → Machines → Create. Give it a `name` and a url-safe `slug`
   (e.g. `leg-press-01`) — the slug is what shows up in the QR URL.
2. Go to `/admin` → Exercises → Create. Attach it to the machine, and paste in
   a `video_url` / `photo_url` (host these on Cloudinary, S3, or similar —
   don't serve large video files straight from this app server) plus the
   description and sets/reps text.
3. Generate the QR code: `POST /qr/generate/{machine_id}` (or wire a button
   into the admin later). Download it via `GET /qr/download/{machine_id}`.
4. Print the PNG, laminate it, mount it on the machine.

## Before going to production

- **Switch `DATABASE_URL` to Postgres** — SQLite is fine for local dev, not
  for concurrent production traffic.
- **Add Alembic** for schema migrations once the models stabilize.
- **Move video/photo hosting to Cloudinary or S3** instead of the local
  `app/static/uploads` folder — it won't scale and complicates deploys.
- **Rotate `SECRET_KEY` and `ADMIN_PASSWORD`** — the `.env.example` defaults
  are placeholders only.
- **Rate-limit the public routes** (e.g. via `slowapi`) since `/m/{slug}` has
  no auth by design — anyone can view it once they scan a code.
