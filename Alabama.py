import os
import time
import requests
import pandas as pd

API_KEY = os.environ.get("GOOGLE_PLACES_API_KEY")

URL = "https://places.googleapis.com/v1/places:searchText"

HEADERS = {
    "Content-Type": "application/json",
    "X-Goog-Api-Key": API_KEY,
    "X-Goog-FieldMask": "places.displayName,places.formattedAddress,places.internationalPhoneNumber,places.nationalPhoneNumber,places.websiteUri,places.rating,places.userRatingCount,places.id,nextPageToken"
}

CITIES = [
    "Birmingham", "Montgomery", "Huntsville", "Mobile", "Tuscaloosa",
    "Hoover", "Dothan", "Auburn", "Decatur", "Madison",
    "Florence", "Gadsden", "Vestavia Hills", "Prattville", "Phenix City",
    "Alabaster", "Opelika", "Northport", "Enterprise", "Daphne",
    "Homewood", "Bessemer", "Athens", "Pelham", "Fairhope",
]

all_rows = []

for city in CITIES:
    body = {"textQuery": f"roofing company in {city}, Alabama"}
    page_token = None

    while True:
        if page_token:
            body["pageToken"] = page_token
            time.sleep(2)

        r = requests.post(URL, headers=HEADERS, json=body)
        data = r.json()
        places = data.get("places", [])

        for p in places:
            all_rows.append({
                "name": p.get("displayName", {}).get("text", ""),
                "address": p.get("formattedAddress", ""),
                "phone_international": p.get("internationalPhoneNumber", ""),
                "phone_national": p.get("nationalPhoneNumber", ""),
                "website": p.get("websiteUri", ""),
                "rating": p.get("rating", ""),
                "review_count": p.get("userRatingCount", ""),
                "place_id": p.get("id", ""),
            })

        page_token = data.get("nextPageToken")
        if not page_token:
            break

    print(f"{city}: {len(places)} on last page, {len(all_rows)} total so far")
    time.sleep(1)

df = pd.DataFrame(all_rows)
print(f"\nRaw total: {len(df)}")

# remove duplicate businesses (same place can appear in multiple city searches)
df = df.drop_duplicates(subset="place_id")
print(f"After removing duplicates: {len(df)}")

df.to_excel("alabama_roofing_companies.xlsx", index=False)
print("Saved to alabama_roofing_companies.xlsx")