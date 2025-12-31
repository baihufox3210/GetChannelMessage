# Discord 頻道訊息抓取工具

這個工具可以幫助你抓取指定 Discord 頻道的「所有」歷史訊息，並將其儲存為 `messages.json` 檔案。

## 安裝步驟

1. 確保已安裝 Python 3.8+。
2. 安裝必要的套件：
   ```bash
   pip install requests python-dotenv
   ```
3. 在專案根目錄建立 `.env` 檔案，並填入你的 Token：
   ```env
   DISCORD_TOKEN=你的_TOKEN_放在這裡
   ```

## 使用方法

1. 開啟 `main.py`。
2. 修改 `channel_id` 為你想抓取的頻道 ID。
3. 執行程式：
   ```bash
   python main.py
   ```

---

## 如何獲取 Discord 使用者 Token？

> [!WARNING]
> **請自律使用**：使用 Discord 使用者 Token（Self-botting）違反 Discord 的服務條款。請僅將此工具用於個人備存，切勿用於大規模自動化或騷擾行為，否則有被停權的風險。

1. **開啟 Discord 網頁版**：在電腦瀏覽器登入 [Discord](https://discord.com/app)。
2. **開啟開發者工具**：按下 `F12` 或 `Ctrl+Shift+I` (Mac 為 `Cmd+Option+I`)。
3. **前往 Network (網路) 分頁**：在開發者工具視窗頂部選擇 `Network`。
4. **篩選請求**：在篩選框輸入 `/api`。
5. **觸發請求**：在 Discord 介面隨便點擊一個頻道。
6. **尋找 Token**：
   - 在網路請求列表中點擊任何一個請求（例如 `messages` 或 `typing`）。
   - 在右側的 `Headers` (標頭) 分頁中下捲，找到 `Request Headers`。
   - 尋找 `authorization` 欄位，後面那串長字串就是你的 **Token**。
7. **複製並貼上**：將該字串複製並填入你的 `.env` 檔案中。

> [!CAUTION]
> **千萬不要把 Token 給別人**！任何人拿到你的 Token 就能完全控制你的帳號。