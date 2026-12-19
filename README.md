# StarwayTrade Financial Market Intelligence & V46 Quant MCP Server

[![MCP Endpoint](https://img.shields.io/badge/MCP-Streamable%20HTTP%20%2B%20Stdio-0F766E)](https://starwaytrade.com/developers/)
[![Glama Verified](https://img.shields.io/badge/Glama-Listed-12302A)](https://glama.ai/mcp/connectors/com.starwaytrade/starway-trade-v46-market-and-portfolio-mcp-server)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Official **Model Context Protocol (MCP)** server for [StarwayTrade](https://starwaytrade.com/) — connecting **Claude Desktop, Cursor, Antigravity, Windsurf, and Codex CLI** to a **5-minute fast-lane SEC EDGAR / Federal Register / semiconductor catalyst wire**, strictly causal **V46 cross-asset signals across 22 liquid US benchmarks**, **daily OHLCV K-line event joins**, **FTS5 RAG research synthesis**, and **Paper ($100k) / Real API Portfolio P&L tracking**.

## Tracked 22 Liquid US Benchmarks

- **Semiconductors & AI Memory:** `SNDK` (SanDisk), `MU` (Micron), `NVDA` (NVIDIA), `TSM` (TSMC), `AVGO` (Broadcom), `AMD`, `STX` (Seagate), `WDC` (Western Digital), `SMH`
- **Macro, Rates, Energy & Hedges:** `SPY`, `QQQ`, `TLT`, `GLD`, `SLV`, `USO`, `UUP`, `IBIT`
- **Mega-Cap Tech:** `AAPL`, `MSFT`, `AMZN`, `META`, `TSLA`

> Free public web tools (no API key required):
> - [Free SNDK & 22-Ticker Options Expected Move + IV Crush Calculator](https://starwaytrade.com/tools/sndk-expected-move/)
> - [Live SanDisk (SNDK) Catalysts, 8-for-1 Split Record & Volatility Desk](https://starwaytrade.com/companies/sndk/)
> - [SNDK vs MU Live Comparison](https://starwaytrade.com/compare/sndk-vs-mu/) | [SNDK vs WDC](https://starwaytrade.com/compare/sndk-vs-wdc/)

---

## Quick Start

### Option 1: Hosted Streamable HTTP MCP (Zero Install — Recommended)

Connect any MCP client that supports remote Streamable HTTP directly to `https://starwaytrade.com/mcp`:

```json
{
  "mcpServers": {
    "starwaytrade": {
      "url": "https://starwaytrade.com/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_ST_LIVE_API_KEY"
      }
    }
  }
}
```

- Protocol discovery (`initialize`, `ping`, `tools/list`) works unauthenticated at `https://starwaytrade.com/mcp`.
- Live tool execution (`tools/call`) uses a personal Pro Alpha API key (`st_live_...`) generated at [starwaytrade.com/developers/](https://starwaytrade.com/developers/).

### Option 2: Zero-Dependency Local Python Stdio Server

Requires only Python 3.9+ (standard library only — `pip install` not needed):

```bash
git clone https://github.com/DreamYuki/starwaytrade-mcp-server.git
cd starwaytrade-mcp-server
export STARWAYTRADE_API_KEY="st_live_your_key_here"
python3 starwaytrade_mcp.py
```

#### Claude Desktop / Cursor / Antigravity `mcp_config.json`

```json
{
  "mcpServers": {
    "starwaytrade": {
      "command": "python3",
      "args": ["/absolute/path/to/starwaytrade_mcp.py"],
      "env": {
        "STARWAYTRADE_API_KEY": "st_live_your_key_here"
      }
    }
  }
}
```

---

## 7 Exposed MCP Tools

| Tool | Description |
|---|---|
| `starwaytrade_get_regime` | Live V46 Macro-Liquidity Regime, 22-ticker breadth, USD 3-day momentum vector, 6-pillar worldline scores, and audited 90d/30d/7d T+5 hit rates. |
| `starwaytrade_get_signals` | V46 DirectionGate setups (`DIRECT`, `TRIGGER`, `NO_GATE`) across all 22 tickers with probabilities, target/invalidation zones, and rationale. |
| `starwaytrade_get_worldline` | Single-ticker worldline: up to 120 daily OHLCV bars joined to P0–P3 catalysts (`T0/T+1/T+2/T+5` K-line reactions). |
| `starwaytrade_get_events` | Query 2,750+ purified SEC EDGAR (second-level `acceptanceDateTime`), Federal Register, and wire catalysts by ticker, tier, pillar, date, or keyword. |
| `starwaytrade_ask_rag` | Grounded SQLite FTS5 RAG synthesis and cross-asset causal topology across the StarwayTrade institutional archive. |
| `starwaytrade_get_portfolio` | Live Paper ($100k simulation) and Real API Reported Portfolio mark-to-market P&L, win rate, drawdown, and V46 alignment attribution. |
| `starwaytrade_report_order` | Idempotent paper trade execution or real broker fill ingestion into the visual `/portfolio/` P&L ledger. |

---

## Transparent Pricing

- **Free ($0):** Public 22-ticker hubs, 5 full stories/day, and the Free SNDK & 22-Ticker Options Expected Move + IV Crush Calculator.
- **Plus ($19/month):** Unlimited stories, full archive RAG search, economic calendars, and CSV exports.
- **Pro Alpha ($59/month):** All 22 V46 models, Personal REST API Keys (`st_live_...`), 5-minute Fast-Lane HMAC-SHA256 Webhooks (Discord/Slack/Telegram/JSON), and Official Hosted + Stdio MCP Server.

See full details at [starwaytrade.com/pricing/](https://starwaytrade.com/pricing/) and [starwaytrade.com/developers/](https://starwaytrade.com/developers/).

---

## Disclaimer

StarwayTrade provides independent quantitative market research, primary-source indexing, and historical data synthesis. Nothing in this repository or API constitutes personalized investment advice or automated brokerage execution.
