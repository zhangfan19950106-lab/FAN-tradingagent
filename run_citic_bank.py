#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""YOUR_DEEPSEEK_API_KEY"""YOUR_DEEPSEEK_API_KEY"涓俊閾惰"
CODE = "00998.HK"YOUR_DEEPSEEK_API_KEY"%Y%m%d"YOUR_DEEPSEEK_API_KEY"C:\Users\zhang\Desktop\TradingAgent鎶ュ憡瀛樻斁\{STOCK}_{TODAY}"YOUR_DEEPSEEK_API_KEY"data"YOUR_DEEPSEEK_API_KEY"9agent鍒嗘瀽"YOUR_DEEPSEEK_API_KEY"杈╄"YOUR_DEEPSEEK_API_KEY"https://api.deepseek.com/v1/chat/completions"YOUR_DEEPSEEK_API_KEY"  Neo ERR: {e}"YOUR_DEEPSEEK_API_KEY"  Doc ERR: {e}"YOUR_DEEPSEEK_API_KEY"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
    payload = {"model": "deepseek-chat", "messages": [{"role": "user", "content": prompt}],
               "temperature": temp, "max_tokens"YOUR_DEEPSEEK_API_KEY"POST"YOUR_DEEPSEEK_API_KEY"choices"][0]["message"]["content"YOUR_DEEPSEEK_API_KEY"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
    payload = {"model": "deepseek-reasoner", "messages": [{"role": "user", "content": prompt}],
               "max_tokens"YOUR_DEEPSEEK_API_KEY"POST"YOUR_DEEPSEEK_API_KEY"choices"][0]["message"]["content"YOUR_DEEPSEEK_API_KEY"=== {STOCK}({CODE}) 鏁版嵁閲囬泦 ===")

# 1) NeoData涓绘煡璇?d = neo(f"YOUR_DEEPSEEK_API_KEY")
items = d.get("data",{}).get("apiData",{}).get("apiRecall"YOUR_DEEPSEEK_API_KEY"neodata.json"), "w", encoding="utf-8"YOUR_DEEPSEEK_API_KEY"  涓绘煡璇? {len(items)}鏉? neodata.json saved")

# 2) 鏃ョ嚎
dl = neo(f"YOUR_DEEPSEEK_API_KEY")
items_dl = dl.get("data",{}).get("apiData",{}).get("apiRecall"YOUR_DEEPSEEK_API_KEY"content","")
    if len(c) > 200 and ("鏃ユ湡" in c or "鏀剁洏" in c or "ma"YOUR_DEEPSEEK_API_KEY"锛圢eoData鏃犵嫭绔嬫棩绾胯繑鍥烇級")
daily_txt = "\n\n=====\n\n"YOUR_DEEPSEEK_API_KEY"daily_lines.txt"), "w", encoding="utf-8"YOUR_DEEPSEEK_API_KEY"  鏃ョ嚎: {len(daily_txt)}B"YOUR_DEEPSEEK_API_KEY"鍒╂鼎琛?, f"YOUR_DEEPSEEK_API_KEY"),
                     ("璧勪骇璐熷€鸿〃", f"YOUR_DEEPSEEK_API_KEY"),
                     ("鐜伴噾娴侀噺琛?, f"YOUR_DEEPSEEK_API_KEY")]:
    dd = neo(qstr)
    conts = [it.get("content","")[:3000] for it in dd.get("data",{}).get("apiData",{}).get("apiRecall",[])]
    txt = "\n\n=====\n\n"YOUR_DEEPSEEK_API_KEY"{fname}.txt"), "w", encoding="utf-8"YOUR_DEEPSEEK_API_KEY"  {fname}: {len(txt)}B"YOUR_DEEPSEEK_API_KEY"content","") for it in items if "鎶€鏈? in it.get("type",""YOUR_DEEPSEEK_API_KEY"鎶€鏈寚鏍?txt"), "w", encoding="utf-8") as f:
    f.write("\n\n".join(tech_lines[:3]))
print(f"YOUR_DEEPSEEK_API_KEY")

# 5) 琛屾儏
quote_lines = [it.get("content","") for it in items if "basic" in it.get("type","") or "琛屾儏" in it.get("type",""YOUR_DEEPSEEK_API_KEY"琛屾儏.txt"), "w", encoding="utf-8") as f:
    f.write("\n\n".join(quote_lines[:3]))
print(f"YOUR_DEEPSEEK_API_KEY")

# 6) 璧勯噾娴佸悜
fund_lines = [it.get("content","") for it in items if "璧勯噾" in it.get("type",""YOUR_DEEPSEEK_API_KEY"璧勯噾娴佸悜.txt"), "w", encoding="utf-8") as f:
    f.write("\n\n".join(fund_lines[:3]))
print(f"YOUR_DEEPSEEK_API_KEY")

# 7) 鏂伴椈
nd = neo_doc(f"YOUR_DEEPSEEK_API_KEY")
docs_raw = nd.get("data",{}).get("docData",{}).get("docRecall"YOUR_DEEPSEEK_API_KEY"docList",[]):
        all_news.append(f"YOUR_DEEPSEEK_API_KEY")
news_text = "\n\n"YOUR_DEEPSEEK_API_KEY"鏂伴椈.txt"), "w", encoding="utf-8"YOUR_DEEPSEEK_API_KEY"  鏂伴椈: {len(news_text)}B, {len(all_news)}鏉?)

# 8) 鐮旀姤
yr = neo_doc(f"YOUR_DEEPSEEK_API_KEY")
yr_items = []
for dl in yr.get("data",{}).get("docData",{}).get("docRecall",[]):
    for d2 in dl.get("docList",[]):
        yr_items.append(f"YOUR_DEEPSEEK_API_KEY")
yr_txt = "\n\n"YOUR_DEEPSEEK_API_KEY"鐮旀姤.txt"), "w", encoding="utf-8"YOUR_DEEPSEEK_API_KEY"  鐮旀姤: {len(yr_txt)}B, {len(yr_items)}鏉?)

# ================== 鏋勫缓Context ==================
data_in_memory = {}
for it in items:
    t = it.get("type","")
    c = it.get("content","")
    if "basic" in t or "琛屾儏" in t: data_in_memory["琛屾儏"] = c[:2000]
    elif "鎶€鏈? in t: data_in_memory["鎶€鏈潰"] = c[:2000]
    elif "璧勯噾" in t: data_in_memory["璧勯噾娴佸悜"] = c[:1000]
    elif "璐㈠姟" in t or "profit" in t.lower(): data_in_memory["璐㈠姟鏁版嵁"] = c[:3000]
data_in_memory["鏃ョ嚎"] = daily_txt[:2000]
for k in ["鍒╂鼎琛?,"璧勪骇璐熷€鸿〃","YOUR_DEEPSEEK_API_KEY"{k}.txt"YOUR_DEEPSEEK_API_KEY"r", encoding="utf-8"YOUR_DEEPSEEK_API_KEY"鏂伴椈"YOUR_DEEPSEEK_API_KEY"鐮旀姤"] = yr_txt[:2000]

print(f"\n鏁版嵁婧愭鏌?")
for k in ["琛屾儏","鎶€鏈潰","璧勯噾娴佸悜","鏃ョ嚎","鍒╂鼎琛?,"璧勪骇璐熷€鸿〃","鐜伴噾娴侀噺琛?,"鏂伴椈","鐮旀姤"YOUR_DEEPSEEK_API_KEY"")
    print(f"YOUR_DEEPSEEK_API_KEY")

local_files = sorted([(fn, os.path.getsize(os.path.join(DATA_DIR, fn)))
    for fn in os.listdir(DATA_DIR) if os.path.isfile(os.path.join(DATA_DIR, fn))])
data_audit_txt = "\n".join([
    f"data鏂囦欢澶? {DATA_DIR}",
    f"鏂囦欢鏁? {len(local_files)}",
    *[f"  鈹?{fn} ({sz} bytes)"YOUR_DEEPSEEK_API_KEY"## 鏈湴鏁版嵁瀹¤\n{data_audit_txt}"]
for k in ["琛屾儏","璧勯噾娴佸悜","鎶€鏈潰","鏃ョ嚎","鍒╂鼎琛?,"璧勪骇璐熷€鸿〃","鐜伴噾娴侀噺琛?,"鏂伴椈","鐮旀姤"YOUR_DEEPSEEK_API_KEY"### {k}\n{data_in_memory[k]}")
ctx_str = "\n\n".join(ctx_parts)
print(f"\nContext: {len(ctx_str)} chars"YOUR_DEEPSEEK_API_KEY"\n=== 9Agent 骞惰鍒嗘瀽 ===")

agents_prompts = {
    "鎶€鏈垎鏋愬笀": f"""YOUR_DEEPSEEK_API_KEY""",

    "鍩烘湰闈㈠垎鏋愬笀": f"""YOUR_DEEPSEEK_API_KEY""",

    "鎯呯华鍒嗘瀽甯?: f"""YOUR_DEEPSEEK_API_KEY""",

    "鏂伴椈鍒嗘瀽甯?: f"""YOUR_DEEPSEEK_API_KEY""",

    "澶氬ご": f"""YOUR_DEEPSEEK_API_KEY""",

    "绌哄ご": f"""YOUR_DEEPSEEK_API_KEY""",

    "婵€杩涢鎺?: f"""YOUR_DEEPSEEK_API_KEY""",

    "淇濆畧椋庢帶": f"""YOUR_DEEPSEEK_API_KEY""",

    "涓€ч鎺?: f"""YOUR_DEEPSEEK_API_KEY"""YOUR_DEEPSEEK_API_KEY"  [{name}]...", end=" "YOUR_DEEPSEEK_API_KEY"agent_{name}.md"), "w", encoding="utf-8") as f:
            f.write(f"# {name} 鍒嗘瀽\n\n{ans}\n")
        print(f"{len(ans)} chars"YOUR_DEEPSEEK_API_KEY"ERROR: {e}"YOUR_DEEPSEEK_API_KEY"  [缁勫悎缁忕悊]...", end=" ", flush=True)
all_views = ""
for name in ["鎶€鏈垎鏋愬笀","鍩烘湰闈㈠垎鏋愬笀","鎯呯华鍒嗘瀽甯?,"鏂伴椈鍒嗘瀽甯?,"澶氬ご","绌哄ご","婵€杩涢鎺?,"淇濆畧椋庢帶","YOUR_DEEPSEEK_API_KEY""YOUR_DEEPSEEK_API_KEY"\n### {name}\n{v}\n"

pm_prompt = f"""YOUR_DEEPSEEK_API_KEY"""YOUR_DEEPSEEK_API_KEY"缁勫悎缁忕悊"YOUR_DEEPSEEK_API_KEY"agent_缁勫悎缁忕悊.md"), "w", encoding="utf-8") as f:
    f.write(f"# 缁勫悎缁忕悊缁堣\n\n{pm_ans}")
print(f" {len(pm_ans)} chars"YOUR_DEEPSEEK_API_KEY"\n=== 鐩戝伐Agent锛堝鏌?鎵撳洖-鍐嶅锛?===")

required_fields = {
    "鎶€鏈垎鏋愬笀": ["缁煎悎璇勫垎", "鎿嶄綔寤鸿", "鎶€鏈鐐?],
    "鍩烘湰闈㈠垎鏋愬笀": ["缁煎悎璇勫垎", "鎿嶄綔寤鸿", "鍩烘湰闈㈣鐐?],
    "鎯呯华鍒嗘瀽甯?: ["缁煎悎璇勫垎", "鎿嶄綔寤鸿", "鎯呯华瑕佺偣"],
    "鏂伴椈鍒嗘瀽甯?: ["缁煎悎璇勫垎", "鎿嶄綔寤鸿"],
    "澶氬ご": ["缁煎悎璇勫垎", "鎿嶄綔寤鸿", "鏍稿績鐪嬪閫昏緫"],
    "绌哄ご": ["缁煎悎璇勫垎", "鎿嶄綔寤鸿", "鏍稿績鐪嬬┖閫昏緫"],
    "婵€杩涢鎺?: ["缁煎悎璇勫垎", "鎿嶄綔寤鸿", "鏍稿績鐪嬪閫昏緫"],
    "淇濆畧椋庢帶": ["缁煎悎璇勫垎", "鎿嶄綔寤鸿", "鏍稿績椋庨櫓"],
    "涓€ч鎺?: ["缁煎悎璇勫垎", "鎿嶄綔寤鸿"],
    "缁勫悎缁忕悊": ["缁煎悎璇勫垎", "鎿嶄綔寤鸿"YOUR_DEEPSEEK_API_KEY""YOUR_DEEPSEEK_API_KEY"鉂?{name}: 杈撳嚭涓虹┖"YOUR_DEEPSEEK_API_KEY"鈿狅笍 {name}: 瀛楁暟浠厈len(text)}锛屽彲鑳借繃浜庢暦琛?)
        for f in fields:
            if f"**{f}**"YOUR_DEEPSEEK_API_KEY"鉂?{name}: 缂哄皯銆寋f}銆嶅瓧娈?)
    scores = {}
    for name in list(agent_results.keys()):
        m = re.search(r'\*\*缁煎悎璇勫垎\*\*\s*:\s*([\d.]+)'YOUR_DEEPSEEK_API_KEY'='*60}")
print(f"鉁?鍏ㄩ儴瀹屾垚锛?)
print(f"  鎶ュ憡: {rp}")
print(f"YOUR_DEEPSEEK_API_KEY")
