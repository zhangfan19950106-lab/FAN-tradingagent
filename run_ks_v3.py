#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""YOUR_DEEPSEEK_API_KEY"""YOUR_DEEPSEEK_API_KEY"蹇墜"
CODE = "01024.HK"
TODAY = "20260512"
DATA_BASE = rf"YOUR_DEEPSEEK_API_KEY"
DATA_DIR = os.path.join(DATA_BASE, "data"YOUR_DEEPSEEK_API_KEY"9agent鍒嗘瀽"YOUR_DEEPSEEK_API_KEY"https://api.deepseek.com/v1/chat/completions"YOUR_DEEPSEEK_API_KEY"  Neo ERR: {e}"YOUR_DEEPSEEK_API_KEY"  Doc ERR: {e}"YOUR_DEEPSEEK_API_KEY"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
    payload = {"model": "deepseek-chat", "messages": [{"role": "user", "content": prompt}],
               "temperature": temp, "max_tokens"YOUR_DEEPSEEK_API_KEY"POST"YOUR_DEEPSEEK_API_KEY"choices"][0]["message"]["content"YOUR_DEEPSEEK_API_KEY"=== 蹇墜 鏁版嵁閲囬泦 ==="YOUR_DEEPSEEK_API_KEY"  琛屾儏+鎶€鏈?璧勯噾+鏃ョ嚎...", end=" ", flush=True)
d = neo(f"YOUR_DEEPSEEK_API_KEY")
items = d.get("data",{}).get("apiData",{}).get("apiRecall"YOUR_DEEPSEEK_API_KEY"neodata.json"), "w", encoding="utf-8"YOUR_DEEPSEEK_API_KEY"{len(items)}鏉? neodata.json={len(neodata_raw)}B")

# 2) 鏃ョ嚎鏁版嵁
print("  鏃ョ嚎CSV/JSON...", end=" ", flush=True)
dl = neo(f"YOUR_DEEPSEEK_API_KEY")
# 灏濊瘯浠庤繑鍥炰腑鎻愬彇鏃ョ嚎
items_dl = dl.get("data",{}).get("apiData",{}).get("apiRecall"YOUR_DEEPSEEK_API_KEY"type","")
    c = it.get("content","")
    # 灏濊瘯瑙ｆ瀽CSV鏍煎紡
    if "csv" in t.lower() or "K绾? in t or "鏃ョ嚎" in t or "daily"YOUR_DEEPSEEK_API_KEY"鏃ユ湡" in c and "鏀剁洏"YOUR_DEEPSEEK_API_KEY"锛圢eoData鏃犵嫭绔嬫棩绾胯繑鍥烇紝閲囩敤鎶€鏈寚鏍囦腑鐨凪A鏁版嵁锛?)
    for it in items:
        t = it.get("type","")
        if "YOUR_DEEPSEEK_API_KEY"杩戞湡浜ゆ槗鏁版嵁:\n" + it.get("content","")[:2000])

daily_txt = "\n\n=====\n\n"YOUR_DEEPSEEK_API_KEY"daily_lines.txt"), "w", encoding="utf-8"YOUR_DEEPSEEK_API_KEY"{len(daily_txt)}B")

# 3) 璐㈠姟涓夎〃鍒嗗埆瀛?print("  鍒╂鼎琛?..", end=" ", flush=True)
d_p = neo(f"YOUR_DEEPSEEK_API_KEY")
items_p = d_p.get("data",{}).get("apiData",{}).get("apiRecall",[])
p_txt = "\n\n=====\n\n".join([it.get("content",""YOUR_DEEPSEEK_API_KEY"鍒╂鼎琛?txt"), "w", encoding="utf-8"YOUR_DEEPSEEK_API_KEY"{len(p_txt)}B")

print("  璧勪骇璐熷€鸿〃...", end=" ", flush=True)
d_b = neo(f"YOUR_DEEPSEEK_API_KEY")
items_b = d_b.get("data",{}).get("apiData",{}).get("apiRecall",[])
b_txt = "\n\n=====\n\n".join([it.get("content",""YOUR_DEEPSEEK_API_KEY"璧勪骇璐熷€鸿〃.txt"), "w", encoding="utf-8"YOUR_DEEPSEEK_API_KEY"{len(b_txt)}B")

print("  鐜伴噾娴侀噺琛?..", end=" ", flush=True)
d_cf = neo(f"YOUR_DEEPSEEK_API_KEY")
items_cf = d_cf.get("data",{}).get("apiData",{}).get("apiRecall",[])
cf_txt = "\n\n=====\n\n".join([it.get("content",""YOUR_DEEPSEEK_API_KEY"鐜伴噾娴侀噺琛?txt"), "w", encoding="utf-8"YOUR_DEEPSEEK_API_KEY"{len(cf_txt)}B")

# 4) 鎶€鏈寚鏍囧崟鐙瓨
print("  鎶€鏈寚鏍?..", end=" "YOUR_DEEPSEEK_API_KEY"type","")
    c = it.get("content","")
    if "YOUR_DEEPSEEK_API_KEY"\n\n"YOUR_DEEPSEEK_API_KEY"鎶€鏈寚鏍?txt"), "w", encoding="utf-8"YOUR_DEEPSEEK_API_KEY"{len(tech_txt)}B")

# 5) 琛屾儏鍗曠嫭瀛?print("  琛屾儏...", end=" "YOUR_DEEPSEEK_API_KEY"type","")
    c = it.get("content","")
    if "basic" in t or "琛屾儏" in t or "quote"YOUR_DEEPSEEK_API_KEY"\n\n"YOUR_DEEPSEEK_API_KEY"琛屾儏.txt"), "w", encoding="utf-8"YOUR_DEEPSEEK_API_KEY"{len(quote_txt)}B")

# 6) 璧勯噾娴佸悜鍗曠嫭瀛?print("  璧勯噾娴佸悜...", end=" "YOUR_DEEPSEEK_API_KEY"type","")
    c = it.get("content","")
    if "璧勯噾" in t or "fund"YOUR_DEEPSEEK_API_KEY"\n\n"YOUR_DEEPSEEK_API_KEY"璧勯噾娴佸悜.txt"), "w", encoding="utf-8"YOUR_DEEPSEEK_API_KEY"{len(fund_txt)}B")

# 7) 鏂伴椈
print("  鏂伴椈...", end=" ", flush=True)
nd = neo_doc(f"YOUR_DEEPSEEK_API_KEY")
docs_raw = nd.get("data",{}).get("docData",{}).get("docRecall"YOUR_DEEPSEEK_API_KEY"docList",[]):
        all_news.append(f"YOUR_DEEPSEEK_API_KEY")
news_text = "\n\n"YOUR_DEEPSEEK_API_KEY"鏂伴椈.txt"), "w", encoding="utf-8"YOUR_DEEPSEEK_API_KEY"{len(news_text)}B, {len(all_news)}鏉?)

# 8) 鐮旀姤
print("  鐮旀姤...", end=" ", flush=True)
yr = neo_doc(f"YOUR_DEEPSEEK_API_KEY")
yr_raw = yr.get("data",{}).get("docData",{}).get("docRecall"YOUR_DEEPSEEK_API_KEY"docList",[]):
        yr_items.append(f"YOUR_DEEPSEEK_API_KEY")
yr_txt = "\n\n"YOUR_DEEPSEEK_API_KEY"鐮旀姤.txt"), "w", encoding="utf-8"YOUR_DEEPSEEK_API_KEY"{len(yr_txt)}B, {len(yr_items)}鏉?)

# ================== 鏋勫缓Context ==================
data_in_memory = {}
for it in items:
    t = it.get("type","")
    c = it.get("content","")
    if "basic" in t or "琛屾儏" in t: data_in_memory["琛屾儏"] = c[:2000]
    elif "鎶€鏈? in t: data_in_memory["鎶€鏈潰"] = c[:2000]
    elif "璧勯噾" in t: data_in_memory["璧勯噾娴佸悜"] = c[:1000]
    elif "璐㈠姟" in t or "profit" in t.lower(): data_in_memory["璐㈠姟鏁版嵁"] = c[:3000]

data_in_memory["鏃ョ嚎"YOUR_DEEPSEEK_API_KEY"鍒╂鼎琛?] = p_txt[:2000]
data_in_memory["璧勪骇璐熷€鸿〃"YOUR_DEEPSEEK_API_KEY"鐜伴噾娴侀噺琛?] = cf_txt[:2000]
if news_text: data_in_memory["鏂伴椈"YOUR_DEEPSEEK_API_KEY"鐮旀姤"] = yr_txt[:2000]

print(f"\n鏁版嵁婧愭鏌?")
for k in ["琛屾儏","鎶€鏈潰","璧勯噾娴佸悜","鏃ョ嚎","鍒╂鼎琛?,"璧勪骇璐熷€鸿〃","鐜伴噾娴侀噺琛?,"鏂伴椈","鐮旀姤"YOUR_DEEPSEEK_API_KEY"")
    status = "YES" if len(v) > 50 else "NO"
    print(f"YOUR_DEEPSEEK_API_KEY")

# data鐜扮姸瀹¤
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

    "婵€杩涢鎺?: f"""YOUR_DEEPSEEK_API_KEY""",

    "绌哄ご": f"""YOUR_DEEPSEEK_API_KEY""",

    "淇濆畧椋庢帶": f"""YOUR_DEEPSEEK_API_KEY""",

    "涓€ч鎺?: f"""YOUR_DEEPSEEK_API_KEY"""YOUR_DEEPSEEK_API_KEY"  [{name}]...", end=" "YOUR_DEEPSEEK_API_KEY"agent_{name}.md")
        with open(fp, "w", encoding="utf-8") as f:
            f.write(f"# {name} 鍒嗘瀽\n\n{ans}\n")
        print(f"{len(ans)} chars"YOUR_DEEPSEEK_API_KEY"ERROR: {e}"YOUR_DEEPSEEK_API_KEY"  [缁勫悎缁忕悊]...", end=" ", flush=True)
all_views = ""
for name in ["鎶€鏈垎鏋愬笀","鍩烘湰闈㈠垎鏋愬笀","鎯呯华鍒嗘瀽甯?,"鏂伴椈鍒嗘瀽甯?,"婵€杩涢鎺?,"绌哄ご","淇濆畧椋庢帶","YOUR_DEEPSEEK_API_KEY""YOUR_DEEPSEEK_API_KEY"\n### {name}\n{v}\n"

pm_prompt = f"""YOUR_DEEPSEEK_API_KEY""YOUR_DEEPSEEK_API_KEY"缁勫悎缁忕悊"YOUR_DEEPSEEK_API_KEY"agent_缁勫悎缁忕悊.md")
with open(fp, "w", encoding="utf-8") as f:
    f.write(f"# 缁勫悎缁忕悊缁堣\n\n{pm_ans}")
print(f" {len(pm_ans)} chars"YOUR_DEEPSEEK_API_KEY"\n=== 鐩戝伐Agent锛堝鏌?鎵撳洖-鍐嶅锛?===")

required_fields = {
    "鎶€鏈垎鏋愬笀": ["缁煎悎璇勫垎", "鎿嶄綔寤鸿", "鎶€鏈鐐?],
    "鍩烘湰闈㈠垎鏋愬笀": ["缁煎悎璇勫垎", "鎿嶄綔寤鸿", "鍩烘湰闈㈣鐐?],
    "鎯呯华鍒嗘瀽甯?: ["缁煎悎璇勫垎", "鎿嶄綔寤鸿", "鎯呯华瑕佺偣"],
    "鏂伴椈鍒嗘瀽甯?: ["缁煎悎璇勫垎", "鎿嶄綔寤鸿"],
    "婵€杩涢鎺?: ["缁煎悎璇勫垎", "鎿嶄綔寤鸿", "鏍稿績鐪嬪閫昏緫"],
    "绌哄ご": ["缁煎悎璇勫垎", "鎿嶄綔寤鸿", "鏍稿績鐪嬬┖閫昏緫"],
    "淇濆畧椋庢帶": ["缁煎悎璇勫垎", "鎿嶄綔寤鸿", "鏍稿績椋庨櫓"],
    "涓€ч鎺?: ["缁煎悎璇勫垎", "鎿嶄綔寤鸿"],
    "缁勫悎缁忕悊": ["缁煎悎璇勫垎", "鎿嶄綔寤鸿"YOUR_DEEPSEEK_API_KEY""YOUR_DEEPSEEK_API_KEY"鉂?{name}: 杈撳嚭涓虹┖"YOUR_DEEPSEEK_API_KEY"鈿狅笍 {name}: 瀛楁暟浠厈len(text)}锛屽彲鑳借繃浜庢暦琛?)
        for f in fields:
            if f"**{f}**"YOUR_DEEPSEEK_API_KEY"鉂?{name}: 缂哄皯銆寋f}銆嶅瓧娈?)
    
    # 璇勫垎鎻愬彇
    scores = {}
    for name in list(agent_results.keys()):
        m = re.search(r'\*\*缁煎悎璇勫垎\*\*\s*:\s*([\d.]+)'YOUR_DEEPSEEK_API_KEY'鉁?鍏ㄩ儴閫氳繃' if not issues else f'鈿狅笍 {len(issues)}涓棶棰?}"YOUR_DEEPSEEK_API_KEY"    {iss}"YOUR_DEEPSEEK_API_KEY"# {STOCK}({CODE}) 鈥?9Agent鍒嗘瀽鎶ュ憡",
    f"鐢熸垚鏃堕棿: {dt}",
    f"妯″瀷: deepseek-chat",
    f"",
    f"## 鏁版嵁鎽樿",
    f"```",
    *[f"YOUR_DEEPSEEK_API_KEY" for k,v in data_in_memory.items()],
    f"YOUR_DEEPSEEK_API_KEY",
    f"YOUR_DEEPSEEK_API_KEY"```",
    f"",
    *[f"YOUR_DEEPSEEK_API_KEY" for name, ans in agent_results.items()],
    "",
    "---",
    f"YOUR_DEEPSEEK_API_KEY"\n"YOUR_DEEPSEEK_API_KEY"缁煎悎鎶ュ憡.md")
with open(rp, "w", encoding="utf-8"YOUR_DEEPSEEK_API_KEY"\n鉁?瀹屾垚锛亄rp}")
print(f"YOUR_DEEPSEEK_API_KEY")
