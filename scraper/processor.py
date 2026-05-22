import json
import re
from geopy.geocoders import Nominatim
from geopy.extra.rate_limiter import RateLimiter
import time

def clean_address(addr):
    # Ensure it starts with Taiwan
    if not addr.startswith("台灣") and not addr.startswith("臺灣") and not addr.startswith("臺北市") and not addr.startswith("台北市"):
        addr = "台北市" + addr
    
    # Pattern like "91~120號"
    match = re.search(r'(\d+)~(\d+)號', addr)
    if match:
        start = int(match.group(1))
        end = int(match.group(2))
        mid = (start + end) // 2
        return re.sub(r'\d+~\d+號', f'{mid}號', addr)
    return addr

def process_burglary_data(input_file, output_file):
    print(f"Processing {input_file}...")
    with open(input_file, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    geolocator = Nominatim(user_agent="social_security_map_proto_v2")
    geocode = RateLimiter(geolocator.geocode, min_delay_seconds=1.5)
    
    processed_data = []
    for item in data[:10]:
        raw_addr = item.get("發生地點", "")
        if not raw_addr: continue
        
        # Try different levels of specificity
        addresses_to_try = [
            clean_address(raw_addr) + ", Taiwan",
            re.sub(r'\d+號', '', clean_address(raw_addr)) + ", Taiwan", # Street level
            raw_addr[:raw_addr.find("區")+1] + ", Taiwan" # District level
        ]
        
        found = False
        for addr in addresses_to_try:
            print(f"Geocoding: {addr}")
            try:
                location = geocode(addr)
                if location:
                    item["lat"] = location.latitude
                    item["lng"] = location.longitude
                    item["display_name"] = location.address
                    processed_data.append(item)
                    print(f"  Found: {location.latitude}, {location.longitude}")
                    found = True
                    break
            except Exception as e:
                print(f"  Error geocoding {addr}: {e}")
            time.sleep(1) # Extra safety
        
        if not found:
            print(f"  Failed to geocode {raw_addr}")
            
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(processed_data, f, ensure_ascii=False, indent=2)
    print(f"Saved {len(processed_data)} processed records to {output_file}")

if __name__ == "__main__":
    process_burglary_data("social-security-map/data/taipei_burglary.json", "social-security-map/data/taipei_burglary_geo.json")
