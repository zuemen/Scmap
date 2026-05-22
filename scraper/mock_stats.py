import json
import random
from datetime import datetime, timedelta

def generate_mock_trends():
    months = ["1月", "2月", "3月", "4月", "5月", "6月"]
    crime_types = ["住宅竊盜", "詐欺", "酒駕", "毒品"]
    
    trends = []
    for ct in crime_types:
        base_value = random.randint(50, 200)
        data_points = []
        for m in months:
            # Add some fluctuation
            val = base_value + random.randint(-20, 20)
            data_points.append({"month": m, "value": val})
            base_value = val # Walk
        trends.append({"type": ct, "data": data_points})
        
    with open("social-security-map/data/crime_trends.json", "w", encoding="utf-8") as f:
        json.dump(trends, f, ensure_ascii=False, indent=2)
    print("Generated mock crime trends for professional dashboard.")

if __name__ == "__main__":
    generate_mock_trends()
