import requests
import json
import csv
from io import StringIO

def fetch_national_crime_stats():
    # Dataset ID 14200: 犯罪資料統計數據
    dataset_url = "https://data.gov.tw/api/v2/rest/dataset/14200"
    
    try:
        print(f"Fetching metadata from {dataset_url}...")
        response = requests.get(dataset_url)
        response.raise_for_status()
        metadata = response.json()
        
        if not metadata.get("success"):
            print("Failed to get dataset metadata.")
            return
            
        # Get the first resource from 'distribution'
        distributions = metadata.get("result", {}).get("distribution", [])
        if not distributions:
            print("No data distribution found.")
            return
            
        # We take the first available CSV
        target_resource = distributions[0]
        download_url = target_resource.get("resourceDownloadUrl")
        print(f"Downloading data from {download_url}...")
        
        data_response = requests.get(download_url)
        data_response.raise_for_status()
        
        # Read CSV data
        data_response.encoding = 'utf-8-sig' # Ensure correct encoding for Chinese
        csv_data = StringIO(data_response.text)
        reader = csv.DictReader(csv_data)
        crime_data = list(reader)
        
        print(f"Successfully downloaded {len(crime_data)} records.")
        
        output_path = "social-security-map/data/national_crime_stats.json"
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(crime_data[:100], f, ensure_ascii=False, indent=2) # Save first 100 for inspection
            
        print(f"Saved to {output_path}")
        
    except Exception as e:
        print(f"Error fetching national crime stats: {e}")

if __name__ == "__main__":
    fetch_national_crime_stats()
