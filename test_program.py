import requests

service_address = "http://127.0.0.1:5007/stale"

# Payload 1: Tests find_stale
payload = {
   "days": 30,
  "items": [
    {"name": "Kickflip", "lastUsed": "2026-06-29"},
    {"name": "Heelflip", "lastUsed": "2026-12-01"},
    {"name": "Pop Shove", "lastUsed": "2026-08-15"},
    {"name": "Ollie", "lastUsed": "2026-11-04"}
  ]
}
response = requests.post(
    service_address,
    json=payload,
    timeout=3,
)

print(response.status_code, response.json())