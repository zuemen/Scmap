import requests
from bs4 import BeautifulSoup

url = "https://www.thb.gov.tw/News_Drunk.aspx?n=11635&sms=13010"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

try:
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
    response.encoding = response.apparent_encoding
    soup = BeautifulSoup(response.text, 'html.parser')
    
    print(f"Status Code: {response.status_code}")
    print("Page Title:", soup.title.string.strip() if soup.title else "No title")
    
    with open("social-security-map/scraper/page.html", "w", encoding="utf-8") as f:
        f.write(soup.prettify())
    print("Saved HTML to social-security-map/scraper/page.html")

except Exception as e:
    print(f"Error: {e}")
