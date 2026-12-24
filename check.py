import sys
import json
import os
from datetime import datetime, timezone
from pathlib import Path
import requests

# Settings: environment variables override these defaults.
TIMEOUT = float(os.getenv("CHECK_TIMEOUT", "5"))
SITES_FILE = Path(os.getenv("SITES_FILE", "sites.txt"))
HISTORY_FILE = Path(os.getenv("HISTORY_FILE", "results/history.json"))

any_down = False
results = []

print("Site".ljust(30), "State".ljust(8), "Status".ljust(8), "Time(ms)")
print("-" * 60)

with SITES_FILE.open("r", encoding="utf-8") as file:
    for line in file:
        url = line.strip()
        if not url:
            continue

        try:
            response = requests.get(url, timeout=TIMEOUT)
            ms = round(response.elapsed.total_seconds() * 1000)
            status_code = response.status_code
            state = "DOWN" if status_code >= 400 else "UP"
        except requests.exceptions.RequestException:
            state = "DOWN"
            status_code = None
            ms = None

        if state == "DOWN":
            any_down = True

        print(url.ljust(30), state.ljust(8),
              str(status_code or "N/A").ljust(8),
              ms if ms is not None else "N/A")

        results.append({
            "time": datetime.now(timezone.utc).isoformat(),
            "site": url,
            "status": state,
            "status_code": status_code,
            "response_time_ms": ms
        })

HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)
history = json.loads(HISTORY_FILE.read_text(encoding="utf-8")) if HISTORY_FILE.exists() else []
history.extend(results)
HISTORY_FILE.write_text(json.dumps(history, indent=2), encoding="utf-8")

sys.exit(1 if any_down else 0)
