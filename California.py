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
    # Southern California
    "Los Angeles", "San Diego", "Long Beach", "Anaheim", "Santa Ana",
    "Irvine", "Riverside", "San Bernardino", "Chula Vista", "Fontana",
    "Oxnard", "Moreno Valley", "Glendale", "Huntington Beach", "Ontario",
    "Rancho Cucamonga", "Oceanside", "Garden Grove", "Corona", "Palmdale",
    "Lancaster", "Torrance", "Pasadena", "Escondido", "Temecula",
    "Murrieta", "Orange", "Fullerton", "Thousand Oaks", "El Monte",
 
    # Bay Area / Northern California
    "San Francisco", "San Jose", "Oakland", "Fremont", "Santa Clara",
    "Sunnyvale", "Concord", "Vallejo", "Berkeley", "Richmond",
    "Antioch", "Daly City", "San Mateo", "Santa Rosa", "Napa",
 
    # Central Valley
    "Fresno", "Bakersfield", "Stockton", "Modesto", "Visalia",
    "Merced", "Salinas", "Chico", "Redding",
 
    # Sacramento region
    "Sacramento", "Elk Grove", "Roseville", "Folsom",
 
    # Central Coast
    "Santa Barbara", "San Luis Obispo", "Santa Cruz", "Ventura",
 
    # Inland Empire / desert
    "Victorville", "Hesperia", "Indio", "Palm Springs",
]
 
all_rows = []
 
for city in CITIES:
    print(f"-- starting {city}...")
    body = {"textQuery": f"roofing company in {city}, California"}
    page_token = None
    page_num = 0
 
    while True:
        page_num += 1
        if page_num > 3:
            print(f"   hit page cap (3), stopping {city} here")
            break
        if page_token:
            body["pageToken"] = page_token
            print(f"   waiting 2s before fetching page {page_num}...")
            time.sleep(2)
 
        print(f"   page {page_num}...", end=" ")
        try:
            r = requests.post(URL, headers=HEADERS, json=body, timeout=15)
            data = r.json()
        except requests.exceptions.RequestException as e:
            print(f"\n  [!] Request failed for {city}, retrying once: {e}")
            time.sleep(5)
            try:
                r = requests.post(URL, headers=HEADERS, json=body, timeout=15)
                data = r.json()
            except requests.exceptions.RequestException as e2:
                print(f"  [!] Retry also failed for {city}, skipping: {e2}")
                break
 
        places = data.get("places", [])
        print(f"got {len(places)} results")
 
        for p in places:
            all_rows.append({
                "name": p.get("displayName", {}).get("text", ""),
                "address": p.get("formattedAddress", ""),
                "phone_international": p.get("internationalPhoneNumber", ""),
                "phone_national": p.get("nationalPhoneNumber", ""),
                "website": p.get("websiteUri", "").split("?")[0],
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
 
df = df.drop_duplicates(subset="place_id")
print(f"After removing duplicates: {len(df)}")
 
df.to_excel("california_roofing_companies.xlsx", index=False)
print("Saved to california_roofing_companies.xlsx")
 
