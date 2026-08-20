import subprocess
import os
import sys

def run_step(name, command):
    print(f"\n>>> Step: {name}")
    try:
        # 不使用 shell=True：命令本來就是參數 list，交給 shell 反而會讓
        # 未來若有任何外部輸入拼進命令就直接變成命令注入；而且在 Windows 上
        # 「list + shell=True」只會執行第一個元素、把後面的參數整個丟掉。
        result = subprocess.run(command, check=True)
        print(f"--- {name} Completed Successfully ---")
    except subprocess.CalledProcessError as e:
        print(f"!!! Error in {name}: {e}")

def main():
    print("========================================")
    print("   National Security Map - Data Updater")
    print("========================================")
    
    # 1. Fetch Open Data (Taipei Burglary etc.)
    run_step("Fetching Taipei Open Data", [sys.executable, "social-security-map/scraper/fetch_open_data.py"])
    
    # 2. Fetch National Crime Stats via API
    run_step("Fetching National API Stats", [sys.executable, "social-security-map/scraper/fetch_national_api.py"])
    
    # 3. Run AI News Extraction
    run_step("Running AI News Agent", [sys.executable, "social-security-map/scraper/news_ai_agent.py"])
    
    # 4. Geocode and Process Data
    run_step("Geocoding & Processing", [sys.executable, "social-security-map/scraper/processor.py"])
    
    print("\n========================================")
    print("All updates complete! Open index.html to view.")
    print("========================================")

if __name__ == "__main__":
    main()
