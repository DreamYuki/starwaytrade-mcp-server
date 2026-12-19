#!/usr/bin/env python3
"""
StarwayTrade V46 Official Stdio MCP Server (Zero External Dependencies — Pure Python 3.10+)
Portal & API Keys: https://starwaytrade.com/developers/

Quick Setup (Claude Desktop / Cursor / Antigravity / Codex CLI):
  1. Download: curl -sSL https://starwaytrade.com/developers/starwaytrade_mcp.py -o starwaytrade_mcp.py
  2. Set STARWAYTRADE_API_KEY="st_live_YOUR_KEY" in your MCP server env config.
  3. Launch command: python3 /path/to/starwaytrade_mcp.py

Also available with ZERO download via hosted Streamable HTTP MCP:
  URL: https://starwaytrade.com/mcp
  Header: Authorization: Bearer st_live_YOUR_KEY
"""
from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE_URL = os.getenv("STARWAYTRADE_API_BASE", "https://starwaytrade.com").rstrip("/")
PROTOCOL_VERSIONS = ("2025-03-26", "2024-11-05")
SERVER_INFO = {"name": "starwaytrade-v46-mcp", "version": "2.5.0"}
SERVER_INSTRUCTIONS = "StarwayTrade V46 institutional financial intelligence server (Pro Alpha). Use starwaytrade_get_regime first for macro liquidity regime and 6-pillar scores, starwaytrade_get_signals for V46 DirectionGate decisions across 22 tracked tickers, starwaytrade_get_worldline for OHLCV bars joined to catalysts, starwaytrade_get_events for P0-P3 historical K-line reaction streams, starwaytrade_ask_rag for full-archive causal synthesis and topology graphs, starwaytrade_get_portfolio to inspect live Paper ($100k sim) and Real Reported P&L + V46 alignment, and starwaytrade_report_order to execute paper trades or ingest real executed broker fills."
TOOLS = json.loads("[{\"name\": \"starwaytrade_get_regime\", \"description\": \"Fetch the live StarwayTrade V46 Macro-Liquidity Regime (e.g. RISK_OFF_TIGHTENING, RISK_ON_EXPANSION, CAPITULATION_SQUEEZE_GUARD), 22-ticker breadth, USD 3-day momentum vector, 6-pillar worldline scores, and audited 90d/30d/7d T+5 DIRECT backtest performance.\", \"inputSchema\": {\"type\": \"object\", \"properties\": {}, \"additionalProperties\": false}, \"annotations\": {\"readOnlyHint\": true, \"idempotentHint\": true, \"openWorldHint\": false}}, {\"name\": \"starwaytrade_get_signals\", \"description\": \"Fetch live StarwayTrade V46 DirectionGate signals across all 22 tracked equities, ETFs, and commodities (NVDA, SNDK, MU, TSM, AVGO, AMD, STX, WDC, SMH, SPY, QQQ, TLT, GLD, SLV, USO, UUP, IBIT, AAPL, MSFT, AMZN, META, TSLA). Optionally filter by gate or symbol.\", \"inputSchema\": {\"type\": \"object\", \"properties\": {\"gate\": {\"type\": \"string\", \"enum\": [\"DIRECT\", \"TRIGGER\", \"NO_GATE\"], \"description\": \"Optional V46 DirectionGate filter (DIRECT = highest conviction).\"}, \"symbol\": {\"type\": \"string\", \"description\": \"Optional ticker symbol (e.g. NVDA, SNDK, MU, GLD, USO, TLT).\"}}, \"additionalProperties\": false}, \"annotations\": {\"readOnlyHint\": true, \"idempotentHint\": true, \"openWorldHint\": false}}, {\"name\": \"starwaytrade_get_worldline\", \"description\": \"Inspect a single ticker worldline: up to 120 daily OHLCV bars, matched P0-P3 historical catalysts with T0/T+1/T+2/T+5 K-line reactions, live V46 DirectionGate thesis, and historical DIRECT audit.\", \"inputSchema\": {\"type\": \"object\", \"properties\": {\"symbol\": {\"type\": \"string\", \"description\": \"Ticker symbol to inspect (e.g. NVDA, SNDK, MU, GLD, USO, TLT, UUP).\"}, \"barsLimit\": {\"type\": \"integer\", \"minimum\": 5, \"maximum\": 120, \"default\": 30, \"description\": \"Number of most recent daily OHLCV bars to include (default 30, max 120).\"}, \"eventsLimit\": {\"type\": \"integer\", \"minimum\": 1, \"maximum\": 50, \"default\": 15, \"description\": \"Maximum matched catalyst events to return (default 15, max 50).\"}}, \"required\": [\"symbol\"], \"additionalProperties\": false}, \"annotations\": {\"readOnlyHint\": true, \"idempotentHint\": true, \"openWorldHint\": false}}, {\"name\": \"starwaytrade_get_events\", \"description\": \"Query the purified StarwayTrade V46 archive (2,750+ catalysts) pre-joined to real daily OHLCV K-line reactions (T0/T+1/T+2/T+5 and 20d volume ratio). Supports ticker, tier, pillar, date, and keyword filters.\", \"inputSchema\": {\"type\": \"object\", \"properties\": {\"symbol\": {\"type\": \"string\", \"description\": \"Optional ticker filter (e.g. NVDA, SNDK, TLT).\"}, \"tier\": {\"type\": \"string\", \"enum\": [\"P0\", \"P01\", \"P1\", \"P2\", \"P3\"], \"description\": \"V46 importance tier filter (P0 = critical macro/tier-1, P01 = P0+P1).\"}, \"pillar\": {\"type\": \"string\", \"enum\": [\"fed_official\", \"trump_policy_geo\", \"us_market_macro\", \"industry_chain\", \"ai_demand\", \"company\"], \"description\": \"Optional 6-pillar worldline taxonomy filter.\"}, \"since\": {\"type\": \"string\", \"description\": \"Start date inclusive (YYYY-MM-DD).\"}, \"query\": {\"type\": \"string\", \"description\": \"Optional full-text FTS5 keyword search.\"}, \"limit\": {\"type\": \"integer\", \"minimum\": 1, \"maximum\": 50, \"default\": 15}}, \"additionalProperties\": false}, \"annotations\": {\"readOnlyHint\": true, \"idempotentHint\": true, \"openWorldHint\": false}}, {\"name\": \"starwaytrade_ask_rag\", \"description\": \"Run full-archive StarwayTrade V46 SQLite FTS5 RAG synthesis. Returns an executive thesis, live V46 DirectionGate card, 4-column causal spillover topology graph (nodes & edges), historical ticker K-line reaction comparison table, and verified citations.\", \"inputSchema\": {\"type\": \"object\", \"properties\": {\"query\": {\"type\": \"string\", \"description\": \"Natural-language research question or cross-asset thesis prompt.\"}, \"symbol\": {\"type\": \"string\", \"description\": \"Optional focus ticker (e.g. NVDA, SNDK, MU).\"}, \"mode\": {\"type\": \"string\", \"enum\": [\"auto\", \"worldline\", \"causal\", \"kline_compare\", \"p0_shock\", \"cross_asset\"], \"default\": \"auto\"}}, \"required\": [\"query\"], \"additionalProperties\": false}, \"annotations\": {\"readOnlyHint\": true, \"idempotentHint\": false, \"openWorldHint\": false}}, {\"name\": \"starwaytrade_get_portfolio\", \"description\": \"Fetch the authenticated user's StarwayTrade Portfolio & P&L Analytics summary across simulated Paper ($100k virtual cash), Real Reported holdings/orders, or Combined view. Returns total equity, return %, realized/unrealized P&L, win rate, profit factor, max drawdown, open positions with live mark prices, and V46 DirectionGate alignment attribution.\", \"inputSchema\": {\"type\": \"object\", \"properties\": {\"mode\": {\"type\": \"string\", \"enum\": [\"paper\", \"real\", \"all\"], \"default\": \"all\", \"description\": \"Portfolio scope: paper ($100k sim), real (reported broker fills/holdings), or all (combined).\"}}, \"additionalProperties\": false}, \"annotations\": {\"readOnlyHint\": true, \"idempotentHint\": true, \"openWorldHint\": false}}, {\"name\": \"starwaytrade_report_order\", \"description\": \"Execute a simulated paper trade or report a real executed broker fill into the user's StarwayTrade Portfolio ledger. Automatically updates cash, open positions, realized P&L, equity curve snapshots, and tags V46 DirectionGate alignment (DIRECT/TRIGGER/NO_GATE/DISCRETIONARY).\", \"inputSchema\": {\"type\": \"object\", \"properties\": {\"mode\": {\"type\": \"string\", \"enum\": [\"paper\", \"real\"], \"default\": \"paper\", \"description\": \"Ledger mode: paper (simulated market fill) or real (broker fill reporting).\"}, \"symbol\": {\"type\": \"string\", \"description\": \"Ticker symbol (e.g. NVDA, SNDK, MU, GLD, SPY).\"}, \"side\": {\"type\": \"string\", \"enum\": [\"BUY\", \"SELL\", \"SHORT\", \"COVER\"], \"description\": \"Order side.\"}, \"quantity\": {\"type\": \"number\", \"minimum\": 0.0001, \"description\": \"Positive share/contract quantity.\"}, \"fill_price\": {\"type\": \"number\", \"minimum\": 0.0001, \"description\": \"Execution price in USD (optional for tracked paper tickers; required for real orders).\"}, \"fee\": {\"type\": \"number\", \"minimum\": 0, \"default\": 0, \"description\": \"Optional commission/fee in USD.\"}, \"client_order_id\": {\"type\": \"string\", \"description\": \"Optional idempotency key from your trading bot or broker to prevent duplicate ingestion.\"}, \"notes\": {\"type\": \"string\", \"description\": \"Optional trade thesis or execution notes.\"}}, \"required\": [\"symbol\", \"side\", \"quantity\"], \"additionalProperties\": false}, \"annotations\": {\"readOnlyHint\": false, \"idempotentHint\": true, \"openWorldHint\": false}}]")


def _api(path: str, *, method: str = "GET", body: dict | None = None) -> dict:
    key = os.getenv("STARWAYTRADE_API_KEY", "").strip()
    if not key:
        raise RuntimeError("STARWAYTRADE_API_KEY is not set. Create a Pro Alpha key at https://starwaytrade.com/developers/")
    headers = {
        "Authorization": f"Bearer {key}",
        "Accept": "application/json",
        "User-Agent": "starwaytrade-mcp-stdio/2.0",
    }
    data = None
    if body is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(body).encode("utf-8")
    req = urllib.request.Request(BASE_URL + path, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="ignore")
        raise RuntimeError(f"StarwayTrade API HTTP {exc.code}: {detail}") from exc


def _call_tool(name: str, args: dict) -> dict:
    if name == "starwaytrade_get_regime":
        return _api("/api/v1/pro/regime")
    if name == "starwaytrade_get_signals":
        q = urllib.parse.urlencode({k: v for k, v in [("gate", str(args.get("gate") or "").upper()), ("symbol", str(args.get("symbol") or "").upper())] if v})
        return _api(f"/api/v1/pro/signals?{q}" if q else "/api/v1/pro/signals")
    if name == "starwaytrade_get_worldline":
        sym = str(args.get("symbol") or "NVDA").strip().upper()
        d = _api(f"/api/v1/pro/worldline/{urllib.parse.quote(sym)}")
        bars_lim = max(5, min(120, int(args.get("barsLimit") or 30)))
        ev_lim = max(1, min(50, int(args.get("eventsLimit") or 15)))
        if isinstance(d.get("bars"), list):
            d["bars"] = d["bars"][-bars_lim:]
        if isinstance(d.get("events"), list):
            d["events"] = d["events"][:ev_lim]
        return d
    if name == "starwaytrade_get_events":
        params = {k: v for k, v in [
            ("symbol", str(args.get("symbol") or "").upper()),
            ("tier", str(args.get("tier") or "").upper()),
            ("pillar", str(args.get("pillar") or "").lower()),
            ("since", str(args.get("since") or "")),
            ("q", str(args.get("query") or "")),
            ("limit", str(max(1, min(50, int(args.get("limit") or 15))))),
        ] if v}
        return _api("/api/v1/pro/events?" + urllib.parse.urlencode(params))
    if name == "starwaytrade_ask_rag":
        qtxt = str(args.get("query") or "").strip()
        if not qtxt:
            raise ValueError("Missing required 'query' argument.")
        return _api("/api/v1/pro/rag", method="POST", body={
            "query": qtxt,
            "symbol": str(args.get("symbol") or "").upper(),
            "mode": str(args.get("mode") or "auto").lower(),
        })
    if name == "starwaytrade_get_portfolio":
        pmode = str(args.get("mode") or "all").strip().lower()
        return _api("/api/v1/pro/portfolio/summary?" + urllib.parse.urlencode({"mode": pmode}))
    if name == "starwaytrade_report_order":
        body = {
            "mode": str(args.get("mode") or "paper").strip().lower(),
            "symbol": str(args.get("symbol") or "").strip().upper(),
            "side": str(args.get("side") or "").strip().upper(),
            "quantity": args.get("quantity"),
            "fee": args.get("fee", 0),
            "clientOrderId": str(args.get("client_order_id") or "").strip(),
            "notes": str(args.get("notes") or "").strip(),
            "source": "mcp",
        }
        if args.get("fill_price") is not None:
            body["fillPrice"] = args.get("fill_price")
        return _api("/api/v1/pro/portfolio/orders", method="POST", body=body)
    raise ValueError(f"Unknown tool: {name}")


def _write_msg(obj: dict, *, framed: bool) -> None:
    raw = json.dumps(obj, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    out = sys.stdout.buffer
    if framed:
        out.write(f"Content-Length: {len(raw)}\r\n\r\n".encode("ascii") + raw)
    else:
        out.write(raw + b"\n")
    out.flush()


def _read_msg() -> tuple[dict | None, bool]:
    inp = sys.stdin.buffer
    while True:
        line = inp.readline()
        if not line:
            return None, False
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.lower().startswith(b"content-length:"):
            length = int(stripped.split(b":", 1)[1].strip())
            while True:
                hdr = inp.readline()
                if not hdr or hdr in (b"\r\n", b"\n"):
                    break
            body = inp.read(length)
            return json.loads(body.decode("utf-8")), True
        return json.loads(stripped.decode("utf-8")), False


def main() -> None:
    while True:
        try:
            msg, framed = _read_msg()
        except Exception as exc:
            sys.stderr.write(f"[starwaytrade-mcp] parse error: {exc}\n")
            sys.stderr.flush()
            continue
        if msg is None:
            break
        req_id = msg.get("id")
        method = str(msg.get("method") or "")
        params = msg.get("params") if isinstance(msg.get("params"), dict) else {}
        if method.startswith("notifications/") or req_id is None:
            continue
        if method == "initialize":
            cver = str(params.get("protocolVersion") or PROTOCOL_VERSIONS[0])
            ver = cver if cver in PROTOCOL_VERSIONS else PROTOCOL_VERSIONS[0]
            _write_msg({"jsonrpc": "2.0", "id": req_id, "result": {
                "protocolVersion": ver,
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": SERVER_INFO,
                "instructions": SERVER_INSTRUCTIONS,
            }}, framed=framed)
        elif method == "ping":
            _write_msg({"jsonrpc": "2.0", "id": req_id, "result": {}}, framed=framed)
        elif method == "tools/list":
            _write_msg({"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}}, framed=framed)
        elif method == "tools/call":
            tname = str(params.get("name") or "")
            targs = params.get("arguments") if isinstance(params.get("arguments"), dict) else {}
            try:
                res = _call_tool(tname, targs)
                _write_msg({"jsonrpc": "2.0", "id": req_id, "result": {
                    "content": [{"type": "text", "text": json.dumps(res, indent=2, ensure_ascii=False)}],
                    "structuredContent": res,
                    "isError": False,
                }}, framed=framed)
            except Exception as exc:
                _write_msg({"jsonrpc": "2.0", "id": req_id, "result": {
                    "content": [{"type": "text", "text": str(exc)}],
                    "isError": True,
                }}, framed=framed)
        else:
            _write_msg({"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Method not found: {method}"}}, framed=framed)


if __name__ == "__main__":
    main()
