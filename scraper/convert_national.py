import json
import re
import random

def convert_national_data():
    print("Converting National Crime Stats to Geocoded Points...")
    try:
        with open("social-security-map/data/national_crime_stats.json", "r", encoding="utf-8") as f:
            data = json.load(f)
        
        # City center coordinates for rough mapping
        city_coords = {
            "台北市": [25.033, 121.565], "新北市": [25.012, 121.465],
            "桃園市": [24.993, 121.301], "台中市": [24.147, 120.673],
            "台南市": [22.999, 120.227], "高雄市": [22.627, 120.301],
            "基隆市": [25.128, 121.741], "新竹市": [24.813, 120.967],
            "新竹縣": [24.838, 121.013], "苗栗縣": [24.560, 120.821],
            "彰化縣": [24.051, 120.516], "南投縣": [23.915, 120.686],
            "雲林縣": [23.709, 120.431], "嘉義市": [23.481, 120.447],
            "嘉義縣": [23.459, 120.332], "屏東縣": [22.669, 120.486],
            "宜蘭縣": [24.702, 121.737], "花蓮縣": [23.987, 121.601],
            "台東縣": [22.758, 121.144], "澎湖縣": [23.571, 119.579],
            "金門縣": [24.449, 118.373], "連江縣": [26.155, 119.940]
        }
        
        processed_points = []
        # Skip the header row if present
        start_idx = 1 if data and data[0].get("type") == "案類" else 0
        
        # Take a representative sample of 2000 points for performance on mobile
        sample_size = min(2000, len(data) - start_idx)
        data_sample = random.sample(data[start_idx:], sample_size)
        
        for item in data_sample:
            county = item.get("oc_county", "")
            base_coords = city_coords.get(county)
            
            if base_coords:
                # Add slight random jitter so markers don't overlap at city center
                lat = base_coords[0] + (random.random() - 0.5) * 0.08
                lng = base_coords[1] + (random.random() - 0.5) * 0.08
                
                processed_points.append({
                    "type": item.get("type", "治安案件"),
                    "date": f"{item.get('oc_year')}/{item.get('oc_data')}",
                    "location": f"{county}{item.get('oc_region', '')}",
                    "lat": round(lat, 5),
                    "lng": round(lng, 5)
                })
                
        with open("social-security-map/data/national_crime_geo.json", "w", encoding="utf-8") as f:
            json.dump(processed_points, f, ensure_ascii=False, indent=2)
        print(f"Successfully processed {len(processed_points)} national crime points.")
        
    except Exception as e:
        print(f"Error converting national data: {e}")

if __name__ == "__main__":
    convert_national_data()
