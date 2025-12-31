from os import getenv
from dotenv import load_dotenv

import requests

import json
import time

load_dotenv()

headers = {
    "Authorization": f"Bot {getenv('DISCORD_TOKEN')}",
    "Content-Type": "application/json"
}

channel_id = "1420329629838741566"
all_messages = []
before = None

print(f"開始抓取頻道 {channel_id} 的訊息...")

while True:
    url = f"https://discord.com/api/v10/channels/{channel_id}/messages?limit=100"

    if before:
        url += f"&before={before}"
    
    response = requests.get(url, headers=headers)
    
    if response.status_code != 200:
        print(f"錯誤: 取得訊息失敗: {response.status_code}")
        print(response.text)
        break
        
    messages = response.json()
    if not messages:
        break
        
    all_messages.extend(messages)
    before = messages[-1]['id']
        
    time.sleep(0.5)

with open("messages.json", "w", encoding="utf-8") as f:
    json.dump(all_messages, f, ensure_ascii=False, indent=4)

print(f"抓取完成！總共抓取 {len(all_messages)} 條訊息，已儲存至 messages.json")
