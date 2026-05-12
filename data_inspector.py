#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""YOUR_DEEPSEEK_API_KEY"宓屽叆鏈€缁?report/data 鐩綍
7. 濡傛灉鏁版嵁鏈夐噸澶ч棶棰橈紙杩囨湡浠锋牸銆佺己澶卞叧閿瓧娈碉級锛屽彂鍑?ALERT

V2 鏂板锛氬湪 Context 涓爣璁颁竴浠界粰鍏朵粬 Agent 鍙傝€冪殑鏁版嵁鎽樿锛堥伩鍏?Agent 璇婚敊浠锋牸锛?"""YOUR_DEEPSEEK_API_KEY"""YOUR_DEEPSEEK_API_KEY"has_issues": bool,  # 鏄惁鏈夐噸澶ч棶棰?        "alert": str,        # 璀﹀憡淇℃伅
        "quality_report": str, # 鍙鎶ュ憡
        "data_anchor"YOUR_DEEPSEEK_API_KEY"""YOUR_DEEPSEEK_API_KEY"## 鏁版嵁鐩戠潱鎶ュ憡\n"YOUR_DEEPSEEK_API_KEY"### 1. 鏈湴鏃ョ嚎鏁版嵁")
        report_lines.append(f"- 鎬昏鏁? {n_rows}"YOUR_DEEPSEEK_API_KEY"- 鏃ユ湡鑼冨洿: {first_date} ~ {last_date}"YOUR_DEEPSEEK_API_KEY"- 鏈€鏂颁氦鏄撴棩: {last_date}"YOUR_DEEPSEEK_API_KEY"- 鏈€鏂版敹鐩樹环: {last_close}"YOUR_DEEPSEEK_API_KEY"鏃ョ嚎鏈€鏂版敹鐩? {last_close}"YOUR_DEEPSEEK_API_KEY"鈿狅笍 鏈€鏂版敹鐩樹环涓?鎴栫┖鍊硷紒"YOUR_DEEPSEEK_API_KEY"  鈿狅笍 娉ㄦ剰锛氫环鏍艰緝楂?({last_close})锛岀‘璁ゅ崟浣嶆纭?)
            
            # 璁＄畻绠€鍗曞洖鎶?            closes_vals = []
            for r in all_rows:
                v = r[close_idx]
                if v is not None:
                    try:
                        closes_vals.append(float(v))
                    except:
                        pass
            if len(closes_vals) >= 20:
                ret_5d = (closes_vals[-1] - closes_vals[-5]) / closes_vals[-5] * 100
                ret_20d = (closes_vals[-1] - closes_vals[-20]) / closes_vals[-20] * 100
                high_20d = max(closes_vals[-20:])
                low_20d = min(closes_vals[-20:])
                report_lines.append(f"- 5鏃ユ定璺屽箙: {ret_5d:+.2f}%"YOUR_DEEPSEEK_API_KEY"- 20鏃ユ定璺屽箙: {ret_20d:+.2f}%"YOUR_DEEPSEEK_API_KEY"- 20鏃ユ渶楂? {high_20d:.2f}  鏈€浣? {low_20d:.2f}"YOUR_DEEPSEEK_API_KEY"  鈿狅笍 {rdate} 鍗曟棩娉㈠姩 {dret:+.2f}%"YOUR_DEEPSEEK_API_KEY"鏃ョ嚎琛屾暟: {len(closes_vals)}"YOUR_DEEPSEEK_API_KEY"鉂?鎵句笉鍒癱olumns涓殑close瀛楁"YOUR_DEEPSEEK_API_KEY"col{ci}"YOUR_DEEPSEEK_API_KEY"  鈿狅笍 鍊掓暟绗瑊30-ri}琛?{col_name} 涓虹┖鍊?)
        
        if missing > 0:
            issues.append(f"YOUR_DEEPSEEK_API_KEY"鉂?鏈彁渚涙棩绾挎暟鎹?)
    
    report_lines.append(""YOUR_DEEPSEEK_API_KEY"### 2. NeoData 鏁版嵁婧?)
    
    if item_map:
        n_items = len(item_map)
        total_chars = sum(len(v) for v in item_map.values())
        report_lines.append(f"YOUR_DEEPSEEK_API_KEY")
        data_anchor.append(f"YOUR_DEEPSEEK_API_KEY")
        
        # 妫€鏌ヨ鎯?        price_item = item_map.get("鑲＄エ瀹炴椂琛屾儏", ""YOUR_DEEPSEEK_API_KEY"- 鉁?NeoData 鏈€鏂拌鎯呬环: {neo_price}"YOUR_DEEPSEEK_API_KEY"NeoData琛屾儏浠? {neo_price}"YOUR_DEEPSEEK_API_KEY"鈿狅笍 鏃ョ嚎鏀剁洏浠?{daily_close})涓嶯eoData琛屾儏浠?{neo_price})宸紓{diff_pct:.1f}%"YOUR_DEEPSEEK_API_KEY"- 鉁?鏃ョ嚎 vs NeoData 浠锋牸涓€鑷达紙宸紓{diff_pct:.1f}%锛?)
                    except (ValueError, TypeError):
                        pass
            
            if time_match:
                report_lines.append(f"YOUR_DEEPSEEK_API_KEY")
                last_trade_date = all_rows[-1][date_idx] if date_idx is not None else None
                if last_trade_date:
                    report_lines.append(f"- 鏈€鍚庝氦鏄撴棩: {last_trade_date}"YOUR_DEEPSEEK_API_KEY"鉂?缂哄皯鑲＄エ瀹炴椂琛屾儏鏁版嵁鍧?)
        
        # 妫€鏌ヨ祫閲戞祦鍚?        flow_item = item_map.get("浠婃棩璧勯噾娴佸悜", ""YOUR_DEEPSEEK_API_KEY"- 鉁?璧勯噾娴佸悜: 涓诲姏鍑€娴佸叆={flow_match.group(1)}"YOUR_DEEPSEEK_API_KEY"- 鉁?璧勯噾娴佸悜: 涓诲姏鍑€娴佸叆={flow_match2.group(1)}"YOUR_DEEPSEEK_API_KEY"- 鈿狅笍 璧勯噾娴佸悜鏁版嵁鏍煎紡瑙ｆ瀽澶辫触锛堝唴瀹?{flow_item[:100]}锛?)
        else:
            issues.append("鈿狅笍 缂哄皯浠婃棩璧勯噾娴佸悜"YOUR_DEEPSEEK_API_KEY"鎶€鏈潰淇℃伅", ""YOUR_DEEPSEEK_API_KEY"- 鉁?鎶€鏈寚鏍? {tech_len}瀛楃"YOUR_DEEPSEEK_API_KEY"J鍊?, "KDJ"), ("骞虫粦ADX", "ADX"), ("MACD鏌辩姸鍥?, "MACD"YOUR_DEEPSEEK_API_KEY"  {key}: {m.group(1)}"YOUR_DEEPSEEK_API_KEY"鈿狅笍 缂哄皯鎶€鏈潰淇℃伅"YOUR_DEEPSEEK_API_KEY"鍒╂鼎琛?, "鍒╂鼎琛?), ("璧勪骇璐熷€鸿〃", "璧勪骇璐熷€鸿〃"YOUR_DEEPSEEK_API_KEY"鐜伴噾娴侀噺琛?, "鐜伴噾娴侀噺琛?), ("鍏徃绠€浠?, "YOUR_DEEPSEEK_API_KEY"- 鉁?{label}: {len(item_map[fin_type])}瀛楃"YOUR_DEEPSEEK_API_KEY"- 鉁?{label}(鎵緖fin_type}鈫掑疄闄呯被鍨?{k}'YOUR_DEEPSEEK_API_KEY'鏁版嵁鍧楋紙鍙兘鍦ㄥ叾浠栨枃浠朵腑锛?)
        
        # 妫€鏌ュ競鍦鸿鐐?鐮旀姤
        mrkt_types = [k for k in item_map.keys() if '瑙傜偣' in k or '鐮旀姤' in k or '璇勭骇'YOUR_DEEPSEEK_API_KEY'[\d]+\.[\d]+'YOUR_DEEPSEEK_API_KEY'quality'YOUR_DEEPSEEK_API_KEY'n_issues']}\n"YOUR_DEEPSEEK_API_KEY"__main__":
    # 绠€鍗曟祴璇?    print("data_inspector.py loaded OK")
