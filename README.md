# Discord 頻道訊息抓取工具

這個工具可以幫助你抓取指定 Discord 頻道的「所有」歷史訊息，並將其儲存為 `messages.json` 檔案。

## 安裝步驟

1. 確保已安裝 Python 3.8+。
2. 安裝必要的套件：
   ```bash
   pip install requests python-dotenv
   ```
3. 在專案根目錄建立 `.env` 檔案，填入你的 **Bot Token**：
   ```env
   DISCORD_TOKEN=你的機器人Token字串
   ```

## 使用方法

1. 開啟 `main.py`。
2. 修改 `channel_id` 為你想抓取的頻道 ID。
3. 執行程式：
   ```bash
   python main.py
   ```