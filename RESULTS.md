# RESULTS — WarungLens on QVAC VisionPsy2-490M (local, offline)
Device: Linux x86_64, 4 CPU cores, no GPU. Model: VisionPsy2-490M
q4_k_m-imat + mmproj q8 (~358 MB) via llama.cpp llama-server, temp 0,
--jinja --image-max-tokens 512. Samples are synthetic with exact ground
truth (scripts/make_samples.py) so every number below is checkable.
Run 29 Dec 2026. Raw outputs: results-*.json / results-*.csv.

## 1. Clear shelf (samples/shelf.jpg) — 20.2 s
Expected: Indomie Goreng 12 Rp3.500 · Kopi Sachet 20 Rp1.500 ·
Gula Pasir 1kg 3 Rp17.000 · Teh Botol 450ml 8 Rp5.000 · Sabun Cuci Piring 2 Rp8.500
Model: **5/5 products, all qty and prices exact**, confidence high.
Final CSV: identical, low_stock flagged on Gula (3) and Sabun (2). Corrections: none.

## 2. Receipt / nota (samples/receipt.jpg) — 13.8 s
Expected: Indomie 5×3.500 · Kopi 10×1.500 · Gula 1×17.000 · Teh Botol 4×5.000 (total Rp69.500)
Model: **only first row** (Indomie 5 Rp3.500), output truncated mid-JSON.
App salvaged the complete row, forced confidence=low + needs_check=True
(fail-closed, nothing invented). Final: owner adds the 3 missing rows in the
correction table. **Known limitation of the 490M model on tall receipts** —
shelf photos are the primary flow; 850M likely does better (untested).

## 3. Blurry + occluded shelf (samples/blurry.jpg, tricky) — 19.5 s
Same shelf, Gaussian blur + cardboard box covering the Gula Pasir row.
Model: 4/5 rows exact (Indomie 12, Kopi 20, Teh Botol 8, Sabun 2),
**did not invent the hidden Gula row**. Final: owner re-adds Gula manually.
Corrections marked: 1 missing row (occluded), 0 wrong numbers.

## Parser fixes found by testing (model quirks, handled fail-closed)
- `"qty": 12"` (stray quote) → repaired only inside qty field.
- `price_id: "Rp3.500"` string → parsed to 3500.
- Truncated JSON → salvage complete rows, force needs_check.
- --image-max-tokens 1024 made shelf WORSE (1/5); 512 is the shipped config.
