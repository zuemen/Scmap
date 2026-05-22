import bs4

with open("social-security-map/scraper/page.html", "r", encoding="utf-8") as f:
    soup = bs4.BeautifulSoup(f.read(), 'html.parser')

# Look for the main list of announcements
# Common classes for lists in this type of site: 'list-text', 'news-list', 'table'
for div in soup.find_all('div', class_=True):
    if 'list' in div['class'] or 'content' in div['class']:
        print(f"Found div with class {div['class']}, id {div.get('id')}")
        # Print first few links inside
        links = div.find_all('a', href=True)
        for link in links[:5]:
            print(f"  - {link.text.strip()}: {link['href']}")

# Specifically look for News_Content links
print("\nNews_Content links:")
for a in soup.find_all('a', href=True):
    if 'News_Content.aspx' in a['href']:
        print(f"  - {a.text.strip()}: {a['href']}")
