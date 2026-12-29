# WarungLens — stock counts from one photo, fully offline
Track 01 (Everyday apps), VisionPsy Hackathon. Helps Indonesian warung owners:
photograph a shelf or receipt, QVAC VisionPsy2-490M (local, llama.cpp) lists
products + counts as JSON, the owner corrects flagged rows, exports a stock CSV
with low-stock flags. No cloud, no account, works on a phone-class model.
## Run
1. Build llama.cpp CPU: `cmake -S vendor-llama -B vendor-llama/build -DCMAKE_BUILD_TYPE=Release && cmake --build vendor-llama/build -j4 --target llama-server`
2. Download `VisionPsy2-490M-q4_k_m-imat.gguf` + `mmproj-VisionPsy2-490M-q8.gguf` from huggingface.co/qvac/VisionPsy2-490M-GGUF into `models/`
3. `vendor-llama/build/bin/llama-server -m models/VisionPsy2-490M-q4_k_m-imat.gguf --mmproj models/mmproj-VisionPsy2-490M-q8.gguf --port 8080 -c 4096 --temp 0`
4. `python3 app/warunglens.py samples/shelf1.jpg stock.csv`
Device: Linux x86_64 CPU (4 cores), model VisionPsy2-490M q4_k_m-imat + mmproj q8.
Prompt + parsing: see `app/warunglens.py` (PROMPT constant). VisionPsy2 does all
seeing/counting; app code only prompts, validates JSON, flags unsure rows.
Tests: `python3 tests/test_parse.py`. Results: RESULTS.md.

## Web UI
`python3 app/server.py` -> http://127.0.0.1:8090 (upload, correction table, CSV).
Server flags that matter: `--jinja --image-min-tokens 64 --image-max-tokens 512 -t 4`.
Results (29 Dec 2026): shelf 5/5 exact, blurry/occluded 4/5 no invention,
receipt 1/4 salvaged+flagged. Full honesty in RESULTS.md. Demo: demo.mp4 (16 s).
