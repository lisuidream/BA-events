import json
import os
from datetime import datetime
import requests

SOURCE_URL = "https://raw.githubusercontent.com/SchaleDB/SchaleDB/main/data/jp/raids.json"
OUTPUT_FILE = "events.json"

def fetch_and_convert():
    resp = requests.get(SOURCE_URL, timeout=15)
    resp.raise_for_status()
    raw_data = resp.json()
    today_str = datetime.now().strftime("%Y-%m-%d")
    events = []
    items = raw_data if isinstance(raw_data, list) else raw_data.get("events", [])
    for item in items:
        if not isinstance(item, dict):
            continue
        name = item.get("name") or item.get("title") or ""
        date = str(item.get("date") or item.get("start") or "")[:10]
        event_type = item.get("type") or "活動"
        if name and date and date >= today_str:
            events.append({"name": str(name), "type": str(event_type), "date": date})
    events.sort(key=lambda x: x["date"])
    return events

def main():
    try:
        new_events = fetch_and_convert()
        if new_events:
            with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
                json.dump(new_events, f, ensure_ascii=False, indent=2)
            print(f"已成功更新 {len(new_events)} 筆活動資料。")
        else:
            print("抓到的資料為空，保留原本的 events.json。")
    except Exception as e:
        print(f"更新失敗，保留原本的 events.json。錯誤原因：{e}")

if __name__ == "__main__":
    main()
