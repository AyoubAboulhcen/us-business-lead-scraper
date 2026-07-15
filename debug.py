import os
import requests

API_KEY = os.environ.get("GOOGLE_PLACES_API_KEY")

url = "https://places.googleapis.com/v1/places:searchText"

headers = {
    "Content-Type": "application/json",
    "X-Goog-Api-Key": API_KEY,
    "X-Goog-FieldMask": "places.displayName,places.formattedAddress"
}

body = {"textQuery": "roofing company in Birmingham, Alabama"}

r = requests.post(url, headers=headers, json=body)

print("STATUS CODE:", r.status_code)
print("RAW RESPONSE:")
print(r.text)
