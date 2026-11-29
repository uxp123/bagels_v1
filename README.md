# Bagels

**AI-powered fundamental stock analysis, from your terminal.**
One command pulls live financials and the company's latest SEC 10-K, runs them
through a retrieval pipeline, and prints an analyst report with a verdict.

[Preview](#preview) · [Features](#-what-it-does) · [How it works](#-how-it-works) · [Setup](#-setup--running) · [Configuration](#️-configuration-reference) · [Troubleshooting](#-troubleshooting)

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Claude API](https://img.shields.io/badge/LLM-Claude%20Sonnet%204.5-D97757)
![ChromaDB](https://img.shields.io/badge/vectors-ChromaDB-FF6B6B)
![sentence-transformers](https://img.shields.io/badge/embeddings-all--MiniLM--L6--v2-FFBF00)
![Rich](https://img.shields.io/badge/CLI-Rich-00B4AB)
![SEC EDGAR](https://img.shields.io/badge/data-SEC%20EDGAR%20%2B%20yfinance-2E75B6)

---

## Preview

```
$ python bagels_v1.py NVDA

        ██████████
     ███░░░░░░░░░███
   ██░░░░░░░░░░░░░░░██
  █░░░░░░█████░░░░░░░█
 █░░░░███     ███░░░░░█
 █░░░██         ██░░░░█
 █░░░██  BAGELS ██░░░░█
 █░░░██         ██░░░░█
 █░░░░███     ███░░░░░█
  █░░░░░░█████░░░░░░░█
   ██░░░░░░░░░░░░░░░██
     ███░░░░░░░░░███
        ██████████

⠸ Fetching financial metrics...     done
⠸ Fetching SEC 10-K filing...       done
⠸ Running RAG + LLM analysis...     done

╭──────────────────────────────────────────╮
│  NVIDIA Corporation   Stock Price: $214.86  │
╰──────────────────────────────────────────╯

╭──────────── Valuation ─────────────╮  ╭────────── Profitability ───────────╮
│                                    │  │                                    │
│  Trailing P/E              32.9x   │  │  Gross Margin              74.1%   │
│  Forward P/E               17.0x   │  │  Operating Margin          65.6%   │
│  Market Cap                $5.2T   │  │  Profit Margin             63.0%   │
│  EV / EBITDA               31.2x   │  │  Return on Equity         114.3%   │
│  Price to Book             33.2x   │  │  Return on Assets          52.7%   │
│                                    │  │                                    │
╰────────────────────────────────────╯  ╰────────────────────────────────────╯

╭───────── Financial Health ─────────╮  ╭────────────── Growth ──────────────╮
│                                    │  │                                    │
│  Total Debt               $12.8B   │  │  Revenue Growth            85.2%   │
│  Total Cash               $53.2B   │  │  Earnings Growth          214.5%   │
│  Debt to Equity              6.6   │  │  Earnings Q Growth        210.6%   │
│  Current Ratio               3.4   │  │  Free Cash Flow           $46.3B   │
│  Quick Ratio                 2.1   │  │                                    │
│                                    │  │                                    │
╰────────────────────────────────────╯  ╰────────────────────────────────────╯

AI Analysis  (claude-sonnet-4-5)
────────────────────────────────────────────────────────────────────────────────

╭─ Segment Breakdown ──────────────────────────────────────────────────────────╮
│  • Compute & Networking: Data Center accelerated computing, AI solutions,    │
│    and automotive platforms. $193.5B revenue (90% of total), up 67% YoY.     │
│  • Graphics: GeForce GPUs for gaming and RTX for enterprise workstations.    │
│    $22.5B revenue (10% of total), up 57% YoY.                                │
╰──────────────────────────────────────────────────────────────────────────────╯

╭─ Competitive Moat ───────────────────────────────────────────────────────────╮
│  Formidable moat driven by the proprietary CUDA software ecosystem with      │
│  deep developer lock-in, technological leadership in accelerated computing,  │
│  and high switching costs as customers standardize on the platform.          │
╰──────────────────────────────────────────────────────────────────────────────╯

╭─ Risk Factors  5 flagged ────────────────────────────────────────────────────╮
│  ▲ Revenue concentration: one customer represents 22% of total revenue       │
│  ▲ Geopolitical exposure: US export controls on China sales                  │
│  ▲ Competition from hyperscalers developing internal AI chips                │
│  ▲ Inventory risk: $4.5B charge for H20 excess inventory in Q1               │
│  ▲ Valuation depends on sustained exceptional growth                         │
╰──────────────────────────────────────────────────────────────────────────────╯

╭─ Red Flags  4 flagged ───────────────────────────────────────────────────────╮
│  ✗ Gross margin compression from 75.0% to 74.1% YoY                          │
│  ✗ $17.5B invested in illiquid early-stage AI startups                       │
│  ✗ $3.5B in facility lease guarantees as contingent liabilities              │
│  ✗ Debt-to-equity of 6.6 elevated versus historical average                  │
╰──────────────────────────────────────────────────────────────────────────────╯

╭─ Verdict ────────────────────────────────────────────────────────────────────╮
│  Exceptional growth and AI market leadership, but margin compression,        │
│  customer concentration, and extreme multiples warrant caution.      HOLD    │
╰──────────────────────────────────────────────────────────────────────────────╯

                    ─────────────────────────────
        Not financial advice · Bagels v1 · Data via yfinance + SEC EDGAR
```

> Colors are lost in a code block. In the terminal, metrics render green / yellow / red
> by health, risk factors in amber, red flags in red, and the verdict border matches
> the signal.

---

## Table of contents

0. [Preview](#preview)
1. [What it does](#-what-it-does)
2. [How it works](#-how-it-works)
3. [Repository layout](#-repository-layout)
4. [Components in detail](#-components-in-detail)
   - [Metrics fetcher](#1-metrics-fetcher-fetcherpy)
   - [SEC filing fetcher](#2-sec-filing-fetcher-sec_fetcherpy)
   - [Chunker](#3-chunker-chunkerpy)
   - [Retriever](#4-retriever-retrieverpy)
   - [Analyst](#5-analyst-analystpy)
   - [Renderer & exporter](#6-renderer--exporter)
5. [Why section-based chunking](#-why-section-based-chunking)
6. [Requirements](#-requirements)
7. [Setup & running](#-setup--running)
8. [Configuration reference](#️-configuration-reference)
9. [Troubleshooting](#-troubleshooting)
10. [Known issues & limitations](#️-known-issues--limitations)
11. [Roadmap ideas](#-roadmap-ideas)

---

## ✨ What it does

**Bagels** takes a ticker symbol and returns a fundamental analysis report in the
terminal, combining live market metrics with what the company actually wrote in
its most recent annual filing.

|    | Feature | Details |
| --- | --- | --- |
| 📊 | **Live financial metrics** | Pulls 20 fundamentals from yfinance across valuation, profitability, balance sheet, and growth, rendered as four color-coded panels. |
| 📄 | **Real SEC filings** | Downloads the company's latest 10-K from SEC EDGAR and extracts clean plain text from the raw submission file. |
| 🔍 | **Section-aware retrieval** | Splits the filing along its own `Item` headers rather than by word count, so each retrieved chunk is one complete, topically focused section. |
| 🧠 | **LLM analysis** | Sends retrieved context plus live metrics to Claude, which returns structured JSON: segment breakdown, competitive moat, risk factors, red flags, and a BUY / HOLD / SELL verdict. |
| ⚡ | **Fast on repeat runs** | Filings are cached on disk, so a previously analyzed ticker completes in about 35 seconds end to end. |
| 📝 | **Markdown export** | `--export` writes the full report to `reports/<TICKER>_<DATE>.md` for sharing or archiving. |
| 🛡 | **Degrades gracefully** | Invalid tickers, missing metric fields, and non-standard filing formats are each handled rather than crashing. |

---

## 🧠 How it works

Bagels runs a four-stage pipeline. Two independent data sources feed it: **yfinance**
for live market metrics and **SEC EDGAR** for the annual filing. Only the filing goes
through retrieval; the metrics are passed to the model directly.

```mermaid
flowchart TB
    USER["$ python bagels_v1.py AAPL"]

    subgraph Ingest["1 · Ingest"]
        YF["fetcher.py<br/>yfinance → 20 metrics"]
        SEC["sec_fetcher.py<br/>SEC EDGAR → 10-K text"]
    end

    subgraph Index["2 · Chunk & embed"]
        CHUNK["chunker.py<br/>split by Item headers"]
        EMB["all-MiniLM-L6-v2<br/>384-dim embeddings"]
        DB[("ChromaDB<br/>chroma_db/")]
    end

    subgraph Retrieve["3 · Retrieve"]
        Q["retriever.py<br/>3 targeted queries"]
    end

    subgraph Generate["4 · Generate"]
        LLM["analyst.py<br/>Claude API → JSON"]
    end

    OUT["renderer.py · exporter.py<br/>Rich panels + Markdown"]

    USER --> YF
    USER --> SEC
    SEC --> CHUNK --> EMB --> DB
    DB --> Q
    Q --> LLM
    YF --> LLM
    LLM --> OUT
```

### Retrieval flow

The analyst does not retrieve once. It runs three separate queries, each aimed at a
different part of the report, and concatenates the results into a single context block.

| Query | Targets |
| --- | --- |
| `what are the revenue segments and their performance?` | Business and MD&A sections |
| `what is the competitive advantage and moat?` | Business and competition discussion |
| `what are the main risk factors?` | Item 1A |

Each returns the top 3 chunks by cosine similarity, so Claude receives roughly 9
chunks rather than all 25 — and nowhere near the full filing.

### Parsing flow

The raw `full-submission.txt` from EDGAR is not a document. It is a container holding
dozens of sub-documents, and the readable 10-K sits behind two layers of noise.

1. Locate `<TYPE>10-K` and slice to the matching `</DOCUMENT>`, discarding the SEC header and every other exhibit in the submission.
2. Skip forward to the literal string `UNITED STATES`, which is where the human-readable filing begins. Everything before it is an XBRL block — machine-readable financial markup that would otherwise dominate the extracted text.
3. Strip remaining HTML with BeautifulSoup, collapse blank lines, and return plain text.
4. Split on `Item N.\xa0` — a **non-breaking space**, not a regular one. This detail matters: the table of contents uses `Item 1.Business` with no separator, so matching on the non-breaking space skips the TOC and lands on the real section bodies.

---

## 🗂 Repository layout

```
bagels/
├── README.md              ← you are here
├── bagels_v1.py           ← entry point: argument parsing, progress display, orchestration
├── fetcher.py             ← yfinance metrics → dict of 20 fundamentals
├── sec_fetcher.py         ← SEC EDGAR download + XBRL/HTML extraction → plain text
├── chunker.py             ← section-based splitting, embedding, ChromaDB storage
├── retriever.py           ← query embedding + top-k semantic search
├── analyst.py             ← prompt construction + Claude API → structured JSON
├── renderer.py            ← Rich panels for metrics and AI analysis
├── exporter.py            ← Markdown report writer
├── formatter.py           ← percentage and large-number formatting
├── requirements.txt
├── .env                   ← ANTHROPIC_API_KEY (not committed)
├── .gitignore             ← ignores .env, chroma_db/, sec-edgar-filings/, __pycache__/
├── chroma_db/             ← persistent vector store (generated)
├── sec-edgar-filings/     ← downloaded 10-K filings (generated, cached)
└── reports/               ← exported Markdown reports (generated)
```

---

## 🧩 Components in detail

### 1. Metrics fetcher (`fetcher.py`)

Wraps `yf.Ticker(ticker).info` and extracts 20 fields across four categories.

| Category | Fields |
| --- | --- |
| **Valuation** | `currentPrice`, `trailingPE`, `forwardPE`, `marketCap`, `priceToBook`, `enterpriseToEbitda` |
| **Profitability** | `grossMargins`, `operatingMargins`, `profitMargins`, `returnOnEquity`, `returnOnAssets` |
| **Balance sheet** | `totalDebt`, `totalCash`, `debtToEquity`, `currentRatio`, `quickRatio` |
| **Growth** | `freeCashflow`, `revenueGrowth`, `earningsGrowth`, `earningsQuarterlyGrowth` |

Every field is read with `.get(key, 'N/A')`, because coverage varies by company — a
debt-free company has no `debtToEquity`, and newly listed companies often lack growth
figures. An invalid ticker returns `None` rather than a dict of 20 `'N/A'` values,
detected by checking whether `longName` came back empty.

### 2. SEC filing fetcher (`sec_fetcher.py`)

Downloads via `sec-edgar-downloader` into `sec-edgar-filings/<TICKER>/10-K/<accession>/`,
then runs the four-step extraction described in [Parsing flow](#parsing-flow).

Two details worth noting:

- **Caching.** The download is skipped entirely if `sec-edgar-filings/<TICKER>/10-K` already exists. Filings are large and EDGAR is rate-limited, so re-downloading on every run is both slow and impolite.
- **Hidden files.** `os.listdir()` returns `.DS_Store` on macOS, and it sorts before the accession folder. Entries beginning with `.` are filtered out before indexing, otherwise the path resolves to a file and raises `NotADirectoryError`.

### 3. Chunker (`chunker.py`)

Two strategies, with automatic fallback.

| Strategy | When it runs | Output on a typical 10-K |
| --- | --- | --- |
| **Section-based** | Primary. Matches 15 standard `Item N.\xa0` headers. | ~25 chunks, each one complete section |
| **Word-based** | Fallback when fewer than 4 headers are found | ~64 chunks of 500 words, 50-word overlap |

Sections longer than `MAX_CHUNK_WORDS` (1500) are subdivided with the word-based
splitter at a 100-word overlap, so Item 1A and Item 7 — routinely several thousand
words — do not produce chunks too large to retrieve usefully. Sections under 50 words
are dropped as headings with no body.

Embeddings come from `all-MiniLM-L6-v2` (384 dimensions) and are written to a
`PersistentClient` at `chroma_db/`, one collection per ticker. Collections are opened
with `get_or_create_collection` so re-running a ticker does not raise.

### 4. Retriever (`retriever.py`)

Embeds the query with the same model, then calls `collection.query(n_results=3)`.
The model is instantiated at module level rather than inside the function — loading it
per call meant it was being re-initialized three times per run.

### 5. Analyst (`analyst.py`)

Builds a single prompt containing the formatted metrics dict and the concatenated
retrieved chunks, and asks for a fixed JSON shape:

```json
{
  "segments": ["...", "..."],
  "moat": "...",
  "risks": ["...", "...", "..."],
  "red_flags": ["...", "..."],
  "verdict": "BUY | HOLD | SELL",
  "verdict_reason": "..."
}
```

The response is stripped of Markdown code fences before `json.loads()`, since the model
frequently wraps JSON in ```` ```json ```` blocks. The parsed dict flows directly into
the renderer, where each key maps to its own panel.

### 6. Renderer & exporter

`renderer.py` draws two blocks. `render_report()` builds four Rich tables and places
them two-up with `Columns` for a 2×2 grid. `render_analysis()` renders the parsed JSON
as bordered panels, with the verdict border colored by signal — green for BUY, yellow
for HOLD, red for SELL.

`exporter.py` writes the same content as Markdown tables and bullet lists to
`reports/<TICKER>_<YYYY-MM-DD>.md`.

---

## 📐 Why section-based chunking

A 10-K has an SEC-mandated structure. Word-based chunking throws that away.

Cutting every 500 words means a chunk can begin partway through a risk factor and end
partway into the MD&A. When that chunk scores well for a query about risk, the model
receives half the answer plus unrelated revenue discussion. Section-based splitting
uses the document's own boundaries, so a chunk retrieved for "risk factors" is Item 1A
and nothing else.

| | Word-based | Section-based |
| --- | --- | --- |
| Split point | Every 500 words | `Item N.` headers |
| Chunks (AAPL FY2025) | 64 | 25 |
| Topic per chunk | Often several | One |
| Works on any document | Yes | Needs standard headers |

The fallback exists because the second row of that table cuts both ways — filings that
deviate from standard formatting yield no header matches, and word-based splitting is
better than no chunks at all.

---

## 🧰 Requirements

### Software

| Tool | Version used | Why |
| --- | --- | --- |
| **Python** | 3.12 | Runtime |
| **pip** | bundled | Installs dependencies |

### Accounts / keys

| Key | Where | Required? |
| --- | --- | --- |
| `ANTHROPIC_API_KEY` | `.env` | **Yes.** The analysis stage calls the Claude API. Get one at [console.anthropic.com](https://console.anthropic.com). |

No key is needed for SEC EDGAR or yfinance. EDGAR asks for a name and email in the
request header as a courtesy, which `sec_fetcher.py` supplies.

### Dependencies (`requirements.txt`)

`anthropic` · `beautifulsoup4` · `chromadb` · `python-dotenv` · `rich` ·
`sec-edgar-downloader` · `sentence-transformers` · `torch` · `transformers` · `yfinance`

> `sentence-transformers` pulls in `torch`, so the first install is large. The embedding
> model itself (~90 MB) downloads from Hugging Face on first run and is cached locally
> afterward.

---

## 🚀 Setup & running

### 1. Clone

```bash
git clone https://github.com/<you>/bagels.git
cd bagels
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add your API key

```bash
echo "ANTHROPIC_API_KEY=your_key_here" > .env
```

`.env` is listed in `.gitignore` and is never committed.

### 5. Run it

```bash
python bagels_v1.py AAPL
```

Expected progress output:

```
⠸ Fetching financial metrics...     done
⠸ Fetching SEC 10-K filing...       done
⠸ Running RAG + LLM analysis...     done
```

followed by the metric panels and the AI analysis.

### 6. Export a report

```bash
python bagels_v1.py AAPL --export
```

```
Report saved to reports/AAPL_2026-11-28.md
```

---

## ⚙️ Configuration reference

| Setting | Location | Default |
| --- | --- | --- |
| Embedding model | `chunker.py`, `retriever.py` → `SentenceTransformer(...)` | `all-MiniLM-L6-v2` |
| Vector store path | `chunker.py`, `retriever.py` → `PersistentClient(path=...)` | `chroma_db` |
| Max words per chunk | `chunker.py` → `MAX_CHUNK_WORDS` | `1500` |
| Fallback chunk size | `chunker.py` → `word_based_split(chunk_size=...)` | `500` words |
| Fallback overlap | `chunker.py` → `word_based_split(overlap=...)` | `50` words |
| Minimum section length | `chunker.py` → section loop | `50` words |
| Section headers | `chunker.py` → `SECTIONS` | 15 entries, `Item 1.\xa0` through `Item 9B.\xa0` |
| Chunks per query | `retriever.py` → `n_results` | `3` |
| Retrieval queries | `analyst.py` → `analyze()` | 3 (segments, moat, risks) |
| Model | `analyst.py` → `client.messages.create` | `claude-sonnet-4-5` |
| Max tokens | `analyst.py` → `max_tokens` | `1000` |
| Filings downloaded | `sec_fetcher.py` → `dl.get(..., limit=...)` | `1` (most recent) |
| Report directory | `exporter.py` → `os.makedirs` | `reports/` |

---

## 🩺 Troubleshooting

| Symptom | Fix |
| --- | --- |
| `Ticker 'XYZ' not found` | The symbol does not exist on Yahoo Finance. Check spelling and that it is US-listed. |
| `NotADirectoryError: .../.DS_Store/full-submission.txt` | Hidden-file filtering was removed from `sec_fetcher.py`. Restore the `if not f.startswith('.')` filter. |
| Chunk count is 64 rather than ~25 | Section matching failed and it fell back to word-based. The headers use a non-breaking space (`\xa0`), not a regular space — confirm `SECTIONS` still has it. |
| `Collection [TICKER] already exist` | `create_collection` is being used instead of `get_or_create_collection` in `chunker.py`. |
| `anthropic.NotFoundError: model: ...` | The model string in `analyst.py` is stale. Check current model names in the Anthropic docs. |
| `json.decoder.JSONDecodeError` | Claude returned something other than clean JSON. The fence-stripping in `analyst.py` handles the common case; raise `max_tokens` if the response is being truncated mid-object. |
| Hugging Face progress bars flood the output | Set `HF_HUB_DISABLE_PROGRESS_BARS=1` **before** importing anything that touches `sentence-transformers`. Import order matters. |
| Stale analysis after changing the chunker | ChromaDB keeps old embeddings. Delete `chroma_db/` and re-run. |

---

## ⚠️ Known issues & limitations

- **Not financial advice.** The verdict is generated text from a language model reading one filing. It is educational tooling, not a recommendation, and it should not be the basis of any investment decision.
- **No baseline comparison.** Metrics are shown without peer or sector context, so a P/E of 33x appears without any indication of whether that is high for the industry.
- **One filing only.** Analysis covers the most recent 10-K, so year-over-year language changes in risk factors or MD&A are invisible.
- **Retrieval quality is unmeasured.** Section-based chunking produces cleaner chunks by inspection, but there is no labeled evaluation set and therefore no precision or recall figure behind that claim.
- **LLM responses are not validated against a schema.** Fences are stripped and the JSON is parsed, but missing keys would surface as a `KeyError` in the renderer rather than a clean error.
- **Analysis is not cached.** Re-running a ticker re-downloads nothing but does issue a fresh API call for an identical result.
- **US filers only.** SEC EDGAR covers companies that file with the SEC; foreign issuers filing 20-F are not supported.
- **No automated tests.** Each module has an `if __name__ == "__main__"` block for manual verification, but there is no test suite.

---

## 🗺 Roadmap ideas

- `--compare TICKER TICKER` for side-by-side analysis of two companies
- Peer benchmarking: show each metric against the sector median
- Threshold-based coloring so out-of-range metrics are visibly flagged
- Cache the Claude response keyed by ticker and date
- Multi-year retrieval across three filings to surface changes in risk language
- Watchlist mode reading tickers from a file and batch-writing reports
- A labeled retrieval evaluation set to actually measure the chunking improvement
- Pydantic schema validation on the LLM response

---

Built with ChromaDB, Claude, and a great deal of time spent discovering that
`\xa0` is not a space.