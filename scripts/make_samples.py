#!/usr/bin/env python3
"""Generate 3 synthetic warung sample images with known ground truth.
Synthetic on purpose: reproducible, no copyrighted photos, exact expected counts.
1 shelf.jpg  - clear shelf labels with quantities
2 receipt.jpg- clear receipt (nota) with prices
3 blurry.jpg - same shelf, blurred + occluded (tricky case)
"""
from PIL import Image, ImageDraw, ImageFilter
import os
os.makedirs("samples", exist_ok=True)
try:
    from PIL import ImageFont
    F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)
    Fs = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 28)
except Exception:
    F = Fs = None

def shelf(path, blur=False):
    img = Image.new("RGB", (900, 620), (245, 240, 225)); d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 900, 70], fill=(30, 110, 70))
    d.text((30, 15), "WARUNG BU TINI - RAK STOK", fill="white", font=F)
    rows = [("Indomie Goreng", 12, "Rp3.500", (220, 60, 40)),
            ("Kopi Sachet", 20, "Rp1.500", (90, 55, 30)),
            ("Gula Pasir 1kg", 3, "Rp17.000", (240, 200, 60)),
            ("Teh Botol 450ml", 8, "Rp5.000", (60, 140, 90)),
            ("Sabun Cuci Piring", 2, "Rp8.500", (70, 120, 200))]
    y = 100
    for name, qty, price, col in rows:
        d.rectangle([30, y, 870, y + 88], fill="white", outline=(180, 170, 150), width=2)
        for i in range(min(qty, 10)):
            d.rectangle([45 + i * 34, y + 18, 72 + i * 34, y + 70], fill=col)
        d.text((410, y + 8), name, fill=(20, 20, 20), font=F)
        d.text((410, y + 48), f"stok {qty} pcs  {price}", fill=(80, 80, 80), font=Fs)
        y += 102
    if blur:
        img = img.filter(ImageFilter.GaussianBlur(4))
        d = ImageDraw.Draw(img); d.rectangle([380, 280, 900, 420], fill=(120, 110, 100))
        d.text((410, 330), "(tertutup kardus)", fill="white", font=Fs)
    img.save(path, quality=90)

def receipt(path):
    img = Image.new("RGB", (700, 760), "white"); d = ImageDraw.Draw(img)
    d.text((40, 30), "NOTA WARUNG BU TINI", fill="black", font=F)
    d.text((40, 85), "29 Des 2026", fill=(90, 90, 90), font=Fs)
    rows = [("Indomie Goreng", 5, 3500), ("Kopi Sachet", 10, 1500),
            ("Gula Pasir 1kg", 1, 17000), ("Teh Botol 450ml", 4, 5000)]
    y = 160; total = 0
    for name, qty, price in rows:
        total += qty * price
        d.text((40, y), f"{name}", fill="black", font=Fs)
        d.text((40, y + 36), f"  {qty} x Rp{price:,} = Rp{qty*price:,}", fill=(60, 60, 60), font=Fs)
        y += 95
    d.line([40, y, 660, y], fill="black", width=2)
    d.text((40, y + 20), f"TOTAL Rp{total:,}", fill="black", font=F)
    img.save(path, quality=92)

shelf("samples/shelf.jpg"); receipt("samples/receipt.jpg"); shelf("samples/blurry.jpg", blur=True)
print("samples written")
