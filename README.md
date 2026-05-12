# FAN-tradingagent 🦞

A multi-agent trading analysis system for Hong Kong stocks, powered by DeepSeek LLMs and NeoData financial API.

## Architecture

**9Agent pipeline:**
1. **Data Inspector (Agent 0)** — data quality check before any analysis
2. **Technical Analyst** — MA/MACD/RSI/Bollinger/ATR/Momentum
3. **Fundamental Analyst** — P&L, balance sheet, cash flow
4. **Sentiment Analyst** — capital flows, northbound funds
5. **News Analyst** — recent news & research reports
6. **Bull Agent** — pure bullish perspective
7. **Bear Agent** — pure bearish perspective
8. **Risk Controllers (x3)** — Aggressive / Conservative / Neutral
9. **Portfolio Manager** — final verdict with debate synthesis

## Quick Start

```bash
# 1. Clone
git clone git@github.com:YOUR_USERNAME/FAN-tradingagent.git
cd FAN-tradingagent

# 2. Set API key
set DEEPSEEK_API_KEY=sk-your-key-here

# 3. Prepare data
#    - Place daily OHLC Excel at your data path
#    - Install NeoData for financial data

# 4. Run analysis
python run_tongcheng.py   # buy-in analysis template
python run_citic_bank.py  # hold/sell analysis template
```

## Files

| File | Purpose |
|:-----|:--------|
| `ta_utils.py` | Core library: prompts, context builder, agent runner, overseer |
| `run_tongcheng.py` | Buy-in analysis template (modify STOCK/CODE/XLSX_FILE) |
| `run_citic_bank.py` | Hold/sell analysis with fee-awareness |
| `run_ks_v3.py` | Full 9Agent example (快手 01024.HK) |
| `data_inspector.py` | Data quality inspection module |

## Models

- **deepseek-chat** — 9Agent analysis (speed priority)
- **deepseek-reasoner** — R1 debate round & final verdict (deep reasoning)

## License

MIT
