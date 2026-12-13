import csv, os, datetime
from importlib.metadata import version
from rpa_demo.config import APP_ENV, cfg

def run_report(brand: str):
    os.makedirs("output", exist_ok=True)
    path = f"output/{cfg['table']}.csv"
    row = [datetime.datetime.now().isoformat(), brand, APP_ENV, version("rpa_demo")]
    with open(path, "a", newline="") as f:
        csv.writer(f).writerow(row)
    print(f"[{APP_ENV}] wrote {row} → {path}; would email {cfg['email_to']}")