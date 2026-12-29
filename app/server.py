#!/usr/bin/env python3
"""WarungLens web UI (stdlib http.server). Upload photo -> VisionPsy2 local
llama-server -> correction table -> CSV download. Fully offline."""
import base64, json, os
from http.server import BaseHTTPRequestHandler, HTTPServer
from warunglens import ask_model, parse, to_csv

PAGE = """<!doctype html><html lang=id><meta charset=utf-8>
<meta name=viewport content="width=device-width,initial-scale=1">
<title>WarungLens</title><style>
body{font-family:system-ui;margin:16px;max-width:760px}h1{color:#1e6e46}
table{border-collapse:collapse;width:100%}td,th{border:1px solid #ccc;padding:6px}
tr.check{background:#fff3cd}tr.low{background:#f8d7da}input{width:90%}
button{background:#1e6e46;color:#fff;border:0;padding:10px 18px;border-radius:8px}
</style><h1>WarungLens</h1>
<p>Foto rak / nota warung &rarr; stok JSON oleh <b>QVAC VisionPsy2</b> lokal (offline).
Baris kuning = ragu, wajib dicek. Merah = stok menipis (&le;3).</p>
<input type=file id=f accept=image/*> <button onclick=go()>Baca foto</button>
<p id=st></p><div id=out></div>
<script>
let items=[];
async function go(){const f=document.getElementById('f').files[0];if(!f)return alert('Pilih foto dulu');
document.getElementById('st').textContent='VisionPsy2 membaca foto (lokal)...';
const b64=await new Promise(r=>{const fr=new FileReader();fr.onload=()=>r(fr.result.split(',')[1]);fr.readAsDataURL(f)});
const res=await fetch('/api/read',{method:'POST',headers:{'Content-Type':'application/json'},
body:JSON.stringify({image:b64,mime:f.type})});const d=await res.json();items=d.items;
let h='<table><tr><th>Produk<th>Qty<th>Harga Rp<th>Yakin<th></tr>';
items.forEach((i,x)=>{h+=`<tr class="${i.needs_check?'check':(i.qty<=3?'low':'')}">
<td><input value="${i.name}" onchange="items[${x}].name=this.value">
<td><input type=number value="${i.qty??''}" onchange="items[${x}].qty=+this.value">
<td><input type=number value="${i.price_idr??''}" onchange="items[${x}].price_idr=+this.value">
<td>${i.confidence}${i.needs_check?' ⚠ cek':''}</tr>`});
h+='</table><p>Catatan model: '+(d.notes||'-')+'</p><button onclick=csv()>Unduh CSV stok</button>';
document.getElementById('out').innerHTML=h;document.getElementById('st').textContent='Selesai. Koreksi baris kuning lalu unduh CSV.'}
async function csv(){const r=await fetch('/api/csv',{method:'POST',headers:{'Content-Type':'application/json'},
body:JSON.stringify({items})});const t=await r.text();
const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([t],{type:'text/csv'}));
a.download='stok-warung.csv';a.click()}
</script></html>"""

class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def _json(self, obj, code=200):
        b = json.dumps(obj).encode(); self.send_response(code)
        self.send_header("Content-Type", "application/json"); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers(); self.wfile.write(PAGE.encode())
    def do_POST(self):
        d = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        if self.path == "/api/read":
            try:
                raw = ask_model(base64.b64decode(d["image"]), d.get("mime", "image/jpeg"))
                self._json(parse(raw))
            except Exception as e:
                self._json({"items": [], "notes": f"model offline: {e}"}, 502)
        elif self.path == "/api/csv":
            items = [{**i, "needs_check": False} for i in d["items"]]
            b = to_csv(items).encode(); self.send_response(200)
            self.send_header("Content-Type", "text/csv"); self.end_headers(); self.wfile.write(b)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8090"))
    print(f"WarungLens http://127.0.0.1:{port} (model: {os.environ.get('LLAMA_URL','127.0.0.1:8080')})")
    HTTPServer(("127.0.0.1", port), H).serve_forever()
