import sys
import requests

any_down = False

print("Site".ljust(30), "State".ljust(8), "Status".ljust(8), "Time(ms)")
print("-" * 60)

with open("sites.txt", "r") as file:
    for line in file:
        url = line.strip()
        if url == "":
            continue

        try:
            response = requests.get(url, timeout=5)
            ms = response.elapsed.total_seconds() * 1000

            if response.status_code >= 400:
                state = "DOWN"
                any_down = True
            else:
                state = "UP"

            print(url.ljust(30), state.ljust(8), str(response.status_code).ljust(8), round(ms))

        except requests.exceptions.RequestException:
            any_down = True
            print(url.ljust(30), "DOWN".ljust(8), "N/A".ljust(8), "N/A")

if any_down:
    sys.exit(1)
else:
    sys.exit(0)
