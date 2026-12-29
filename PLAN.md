# VisionPsy Hackathon — WarungLens
Track 01 Everyday apps. Submission 11 Jan 2027 19:00 WIB – 17 Jan 2027 23:00 WIB (12:00–16:00 UTC).
Prizes 2,750 USDT: 1,250/750/500 + Community Reach 250. Judging: task 40, VisionPsy2 contribution 25, reproducibility 20, difficult cases 10, demo clarity 5.
Required: DoraHacks project, demo video ≤2 min incl. tricky case, public repo with setup/run/device/model/prompt, RESULTS.md (3 examples incl. blurry/confusing, expected vs model vs final, corrections marked).
Model: qvac/VisionPsy2-490M-GGUF q4_k_m-imat + mmproj q8 (~358 MB) via llama.cpp llama-server (local, offline). enable_thinking=False equivalent: greedy temp 0.
App: photo of warung shelf/receipt -> VisionPsy2 structured JSON items -> human correction table -> CSV stock list + low-stock flags. Fail-closed: unparseable/low-confidence rows flagged, never silently invented.
Odds honest: 144 hackers at scan, at least one strong Track-02 repo already public pre-window; top-3 not guaranteed. Edge: real everyday user (Indonesian warung), reproducible stdlib app, honest RESULTS.
TODO parent/browser: register/join https://dorahacks.io/hackathon/visionpsy (id 2527) akun Edwin; submit in window; YouTube demo; Community Reach public feedback link (bukan X oleh agent).
