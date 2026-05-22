import requests
import json
import os

def fetch_safety_locations():
    # Taipei specific safety locations
    url = "https://data.taipei/api/dataset/985743f7-a33e-4ac1-ad2e-81169f7ee71d/resource/2c9b26e7-dca0-4db9-8b5e-92d4c4e0fe7b/download"
    print(f"Fetching Taipei Women and Children Safety Alert Locations from {url}...")
    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        data = response.json()
        print(f"Successfully fetched {len(data)} records.")
        
        output_path = "social-security-map/data/taipei_safety.json"
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"Saved to {output_path}")
        return data
    except Exception as e:
        print(f"Error fetching safety locations: {e}")
        return None

def fetch_taipei_burglary():
    url = "https://data.taipei/api/v1/dataset/93d9bc2d-af08-4db7-a56b-9f0a49226fa3?scope=resourceAquire"
    print(f"Fetching Taipei Residential Burglary from {url}...")
    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        data = response.json()
        # Taipei API returns a wrapper, actual data is in result['results']
        records = data.get('result', {}).get('results', [])
        print(f"Successfully fetched {len(records)} records.")
        
        output_path = "social-security-map/data/taipei_burglary.json"
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(records, f, ensure_ascii=False, indent=2)
        print(f"Saved to {output_path}")
        return records
    except Exception as e:
        print(f"Error fetching Taipei burglary data: {e}")
        return None

if __name__ == "__main__":
    fetch_safety_locations()
    fetch_taipei_burglary()
