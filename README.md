# US Business Lead Scraper (Google Places API)

A Python tool that pulls business listings (name, address, phone, website,
rating) for a given business type across multiple US cities, using the
official Google Places API (New) - not raw web scraping, so it's stable
and ToS-compliant.

Built as a real freelance/lead-generation project. Originally used to pull
roofing company listings across Alabama and California for B2B outreach.

## What it does

- Searches for a business type (e.g. "roofing company") across a list of
  cities in a target state
- Handles pagination automatically (Google returns results in pages)
- Retries automatically on transient network failures
- Removes duplicate listings
- Strips tracking parameters from website URLs
- Exports a clean Excel file

## Tech stack

- Python 3.14
- `requests` - calling the Google Places API
- `pandas` - cleaning and structuring the data
- `openpyxl` - Excel export

## Setup

1. Get a Google Cloud API key with "Places API (New)" enabled
   (see [Google's docs](https://developers.google.com/maps/documentation/places/web-service/text-search))
2. Set it as an environment variable:
   ```
   setx GOOGLE_PLACES_API_KEY "your-key-here"
   ```
3. Install dependencies:
   ```
   pip install requests pandas openpyxl
   ```
4. Edit the `CITIES` list and search query in the script for your target
   business type and region
5. Run it:
   ```
   python scrape_all.py
   ```

## Notes

- Google's Places API is billed per call past a free monthly allowance -
  see [current pricing](https://developers.google.com/maps/documentation/places/web-service/usage-and-billing)
  before running large jobs.
- This project is a template - swap the search query and city list for
  any business type/region.
