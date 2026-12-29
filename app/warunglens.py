#!/usr/bin/env python3
"""WarungLens: photo -> VisionPsy2 (local llama-server) -> corrected stock CSV.
Stdlib only. Model does all seeing; this code only prompts, parses, flags."""
import base64, csv, io, json, os, re, sys, urllib.request

LLAMA = os.environ.get("LLAMA_URL", "http://127.0.0.1:8080/v1/chat/completions")
PROMPT = ("Look at this photo of a small shop shelf or receipt. List every distinct "
 "product you can actually see. Reply ONLY with JSON: "
 '{"items":[{"name":"...","qty":0,"unit":"pcs","price_idr":null,"confidence":"high|low"}],'
 '"notes":"anything blurry, hidden or unsure"}. '
 "Count visible units; if unsure set qty null and confidence low. Never invent products or prices.")

def ask_model(image_bytes, mime="image/jpeg", url=LLAMA):
    b64 = base64.b64encode(image_bytes).decode()
    body = {"model": "visionpsy2", "temperature": 0, "max_tokens": 800,
      "messages": [{"role": "user", "content": [
        {"type": "image_url", "image_url": {"url": f"data:{mime};base64,{b64}"}},
        {"type": "text", "text": PROMPT}]}]}
    req = urllib.request.Request(url, json.dumps(body).encode(),
                                 {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.load(r)["choices"][0]["message"]["content"]

def _num(v):
    if isinstance(v, (int, float)): return v
    if isinstance(v, str):
        s = re.sub(r"[^0-9]", "", v)
        return int(s) if s else None
    return None

def parse(raw):
    m = re.search(r"\{.*\}", raw, re.S)
    if not m: return {"items": [], "notes": "unparseable model output", "raw": raw}
    txt = re.sub(r'("qty":\s*\d+)"', r"\1", m.group(0))  # model quirk: "qty": 12"
    try: d = json.loads(txt)
    except json.JSONDecodeError:
        # salvage complete item objects from truncated output, flag all for check
        salvaged = []
        for obj in re.findall(r"\{[^{}]*\"name\"[^{}]*\}", txt):
            try: salvaged.append(json.loads(obj))
            except json.JSONDecodeError: pass
        if not salvaged: return {"items": [], "notes": "invalid JSON", "raw": raw}
        for _i in salvaged: _i.pop("confidence", None)
        d = {"items": salvaged, "notes": "output truncated by model; salvaged rows, all flagged", "confidence": "low"}
    items = []
    for it in d.get("items", []):
        if not isinstance(it, dict) or not it.get("name"): continue
        qty = _num(it.get("qty"))
        conf = it.get("confidence") or d.get("confidence")
        items.append({"name": str(it["name"]).strip(), "qty": qty,
          "unit": str(it.get("unit") or "pcs"),
          "price_idr": _num(it.get("price_idr", it.get("price_id", it.get("price")))),
          "confidence": conf if conf in ("high", "low") else "low",
          "needs_check": qty is None or conf != "high"})
    return {"items": items, "notes": str(d.get("notes") or ""), "raw": raw}

def to_csv(items):
    out = io.StringIO(); w = csv.writer(out)
    w.writerow(["name", "qty", "unit", "price_idr", "confidence", "needs_check", "low_stock"])
    for i in items:
        w.writerow([i["name"], i["qty"], i["unit"], i["price_idr"], i["confidence"],
                    i["needs_check"], bool(i["qty"] is not None and i["qty"] <= 3)])
    return out.getvalue()

if __name__ == "__main__":
    data = open(sys.argv[1], "rb").read()
    mime = "image/png" if sys.argv[1].lower().endswith(".png") else "image/jpeg"
    result = parse(ask_model(data, mime))
    print(json.dumps(result, indent=2, ensure_ascii=False))
    if len(sys.argv) > 2: open(sys.argv[2], "w").write(to_csv(result["items"]))
