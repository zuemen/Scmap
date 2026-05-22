import json
import feedparser
import re
import datetime

# This is a mock AI Agent for demonstration purposes.
# In a real scenario, this would use the Gemini or OpenAI API to parse the text.
def mock_ai_extract_crime_data(text):
    # Simulated AI logic
    data = {
        "crime_type": "未知",
        "location": "台灣",
        "severity": "中",
        "summary": text[:50] + "..."
    }
    
    if "詐欺" in text or "詐騙" in text:
        data["crime_type"] = "詐欺"
    elif "毒品" in text:
        data["crime_type"] = "毒品"
    elif "酒駕" in text:
        data["crime_type"] = "酒駕"
    elif "竊盜" in text:
        data["crime_type"] = "竊盜"
        
    locations = ["台北", "新北", "桃園", "台中", "台南", "高雄", "新竹", "苗栗", "彰化", "南投", "雲林", "嘉義", "屏東", "宜蘭", "花蓮", "台東"]
    for loc in locations:
        if loc in text:
            data["location"] = loc + "市" if loc in ["台北", "新北", "桃園", "台中", "台南", "高雄", "新竹", "嘉義"] else loc + "縣"
            break
            
    if "破獲" in text or "查獲" in text:
         data["summary"] = "[已破獲] " + data["summary"]
         
    return data

def fetch_and_analyze_news():
    print("Fetching Yahoo Taiwan Social News RSS...")
    # Use Yahoo Social News RSS as an alternative open source for real-time crime incidents
    feed_url = "https://tw.news.yahoo.com/rss/society"
    
    feed = feedparser.parse(feed_url, agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')
    
    if not feed.entries:
        print("Failed to fetch RSS or feed is empty.")
        return
        
    print(f"Found {len(feed.entries)} news items.")
    
    ai_extracted_events = []
    
    for i, entry in enumerate(feed.entries[:10]):
        title = entry.title
        summary = entry.summary
        published = entry.get('published', str(datetime.date.today()))
        link = entry.link
        
        full_text = f"{title}\n{summary}"
        
        print(f"\n[{i+1}] Analyzing: {title}")
        # Run the text through our "AI Agent"
        extracted_info = mock_ai_extract_crime_data(full_text)
        
        event = {
            "source": "警政署新聞",
            "date": published,
            "title": title,
            "link": link,
            "ai_analysis": extracted_info
        }
        ai_extracted_events.append(event)
        
        print(f"  -> {extracted_info['crime_type']} @ {extracted_info['location']}")
        
    output_path = "social-security-map/data/ai_extracted_news.json"
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(ai_extracted_events, f, ensure_ascii=False, indent=2)
    print(f"\nSaved {len(ai_extracted_events)} AI-analyzed events to {output_path}")

if __name__ == "__main__":
    fetch_and_analyze_news()
