import requests
import sys
import json
if len(sys.argv) == 1:
    sys.exit("Missing command-line argument")
elif len(sys.argv) == 2:
    try:
        amount = float(sys.argv[1])
    except ValueError:
        sys.exit("Command-line argument is not a number")
try:
    response = requests.get("https://rest.coincap.io/v3/assets/bitcoin?apiKey=46b8d6bdec6adff1ac1cd0566101b330d00b2bf9a10d2c7aa8ee7df09806e236")
    data = response.json()
    price = float(data["data"]["priceUsd"])
except requests.RequestException:
    sys.exit("Error")

total = amount * price
print(f"${total:,.4f}")
