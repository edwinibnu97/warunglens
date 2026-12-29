# WarungLens — DoraHacks submission draft (submit 11–17 Jan 2027)
Track 01 Everyday apps · VisionPsy Hackathon · solo

**One-liner:** Photo of a warung shelf or receipt → QVAC VisionPsy2 (fully
offline, llama.cpp) → corrected stock CSV with low-stock flags.

**Problem:** Indonesian warung owners count stock by hand; cloud OCR needs
internet + account and invents numbers. WarungLens runs a phone-class model
(VisionPsy2-490M GGUF, ~358 MB) locally, flags every unsure row for human
correction, and never silently invents products or prices (fail-closed).

**How VisionPsy2 is used (25% criterion):** all seeing/counting/reading is
VisionPsy2-490M q4_k_m-imat + mmproj q8 via llama-server, temp 0, structured
JSON prompt (see app/warunglens.py PROMPT). App code only prompts, validates,
flags low-confidence, exports CSV.

**Reproducibility (20%):** stdlib-only Python, synthetic samples with exact
ground truth (scripts/make_samples.py), RESULTS.md with expected vs model vs
final on 3 cases incl. blurry/occluded tricky case, tests/test_parse.py.

**Demo (≤2 min):** shelf photo → JSON → correct flagged row → CSV;
receipt photo → prices; blurry photo → flagged, not invented.

Repo: (isi sesudah push) · Video: (isi sesudah upload)
