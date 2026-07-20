import os

import qrcode

QR_DIR = "app/static/qr_codes"
os.makedirs(QR_DIR, exist_ok=True)


def generate_qr(url: str, slug: str) -> str:
    """Generates a QR PNG encoding `url` and saves it as app/static/qr_codes/<slug>.png."""
    img = qrcode.make(url)
    path = os.path.join(QR_DIR, f"{slug}.png")
    img.save(path)
    return path
