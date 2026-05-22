import os

file_path = "social-security-map/scraper/page.html"
keywords = ["113", "114", "2024", "2025"]

if os.path.exists(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
        for i, line in enumerate(lines):
            for kw in keywords:
                if kw in line:
                    print(f"Line {i}: {line.strip()}")
                    break
else:
    print("File not found.")
