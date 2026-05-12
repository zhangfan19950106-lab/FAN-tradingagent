#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""YOUR_DEEPSEEK_API_KEY"""YOUR_DEEPSEEK_API_KEY"灏忛箯姹借溅"
CODE = "09868.HK"YOUR_DEEPSEEK_API_KEY"%Y%m%d"YOUR_DEEPSEEK_API_KEY"C:\Users\zhang\Desktop\TradingAgent鎶ュ憡瀛樻斁\{STOCK}_{TODAY}"YOUR_DEEPSEEK_API_KEY"data")

# 鏈湴鏃ョ嚎Excel
DAILY_XLSX = r"YOUR_DEEPSEEK_API_KEY"
AGENT_DIR = os.path.join(DATA_BASE, "9agent鍒嗘瀽"YOUR_DEEPSEEK_API_KEY"杈╄"YOUR_DEEPSEEK_API_KEY"https://api.deepseek.com/v1/chat/completions"YOUR_DEEPSEEK_API_KEY"  Neo ERR: {e}"YOUR_DEEPSEEK_API_KEY"  Doc ERR: {e}"YOUR_DEEPSEEK_API_KEY"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
    payload = {"model": "deepseek-chat", "messages": [{"role": "user", "content": prompt}],
               "temperature": temp, "max_tokens"YOUR_DEEPSEEK_API_KEY"POST"YOUR_DEEPSEEK_API_KEY"choices"][0]["message"]["content"YOUR_DEEPSEEK_API_KEY"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
    payload = {"model": "deepseek-reasoner", "messages": [{"role": "user", "content": prompt}],
               "max_tokens"YOUR_DEEPSEEK_API_KEY"POST"YOUR_DEEPSEEK_API_KEY"choices"][0]["message"]["content"YOUR_DEEPSEEK_API_KEY"=== {STOCK}({CODE}) 鏁版嵁閲囬泦 ===")

# 1) NeoData涓绘煡璇?d = neo(f"YOUR_DEEPSEEK_API_KEY")
items = d.get("data",{}).get("apiData",{}).get("apiRecall"YOUR_DEEPSEEK_API_KEY"neodata.json"), "w", encoding="utf-8"YOUR_DEEPSEEK_API_KEY"  涓绘煡璇? {len(items)}鏉? neodata.json saved"YOUR_DEEPSEEK_API_KEY"鍚岀▼鏃呰鏃ョ嚎锛堟湰鍦癊xcel锛岃繎30涓氦鏄撴棩锛夛細\n"
    daily_txt += "\n".join([f"YOUR_DEEPSEEK_API_KEY" for _,r in recent.iterrows()])
    daily_txt += f"YOUR_DEEPSEEK_API_KEY"
except Exception as e:
    daily_txt = f"YOUR_DEEPSEEK_API_KEY"\n\n鏈€杩戞敹鐩樹环: {df['close'].iloc[-1] if 'df' in dir() else 'N/A'YOUR_DEEPSEEK_API_KEY'title','')}銆慭n{d2.get('content',''YOUR_DEEPSEEK_API_KEY'\*\*缁煎悎璇勫垎\*\*\s*:\s*([\d.]+)'YOUR_DEEPSEEK_API_KEY'='*60}")
print(f"鉁?鍏ㄩ儴瀹屾垚锛?)
print(f"  鎶ュ憡: {rp}")
print(f"YOUR_DEEPSEEK_API_KEY")
