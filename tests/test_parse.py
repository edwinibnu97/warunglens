import sys; sys.path.insert(0, "app")
from warunglens import parse, to_csv
r = parse('{"items":[{"name":"Indomie Goreng","qty":12,"unit":"pcs","price_idr":3500,"confidence":"high"},{"name":"Kopi sachet","qty":null,"confidence":"low"}],"notes":"blurry corner"}')
assert len(r["items"]) == 2 and r["items"][0]["needs_check"] is False
assert r["items"][1]["needs_check"] is True
assert parse("no json here")["items"] == []
assert "low_stock" in to_csv(r["items"])
print("ok")
