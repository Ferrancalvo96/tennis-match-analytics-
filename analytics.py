import csv
from pathlib import Path

FIELDS = ("first_serves_in","service_points","first_serve_won","second_serve_won","return_points","return_won","winners","unforced_errors","net_attempts","net_won")

def load(path=Path(__file__).parent / "data/matches.csv"):
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        for k in FIELDS:
            r[k] = int(r[k])
            if r[k] < 0:
                raise ValueError("Negative count")
        for a,b in (("first_serves_in","service_points"),("first_serve_won","first_serves_in"),("return_won","return_points"),("net_won","net_attempts")):
            if r[a] > r[b]:
                raise ValueError("Invalid count")
        if r["second_serve_won"] > r["service_points"]-r["first_serves_in"]:
            raise ValueError("Invalid second serve count")
    return rows

def rate(a,b):
    return round(100*a/b,1) if b else None

def summarize(rows):
    if not rows:
        raise ValueError("No matches")
    s = {k:sum(r[k] for r in rows) for k in FIELDS}
    return {"matches":len(rows),"first_serve_in_pct":rate(s["first_serves_in"],s["service_points"]),
            "first_serve_won_pct":rate(s["first_serve_won"],s["first_serves_in"]),
            "second_serve_won_pct":rate(s["second_serve_won"],s["service_points"]-s["first_serves_in"]),
            "return_won_pct":rate(s["return_won"],s["return_points"]),
            "net_won_pct":rate(s["net_won"],s["net_attempts"]),
            "winner_error_balance":s["winners"]-s["unforced_errors"]}
