import os
from datetime import datetime
from formatter import format_percentage, format_large_number


def export_report(ticker, metrics, analysis):
    os.makedirs("reports", exist_ok=True)

    date = datetime.today().strftime("%Y-%m-%d")
    filename = f"reports/{ticker}_{date}.md"

    verdict = analysis['verdict']
    verdict_emoji = {"BUY": "🟢", "HOLD": "🟡", "SELL": "🔴"}.get(verdict, "")

    lines = []

    # header
    lines.append(f"# {metrics['Name']}  `{ticker}`")
    lines.append(f"> Generated {date} · Latest 10-K · Data via yfinance + SEC EDGAR\n")
    lines.append(f"**Stock Price:** ${metrics['Stock Price']}\n")
    lines.append("---\n")

    # valuation
    lines.append("## Valuation\n")
    lines.append("| Metric | Value |")
    lines.append("|---|---|")
    lines.append(f"| Trailing P/E | {round(metrics['Trailing P/E'], 1)}x |")
    lines.append(f"| Forward P/E | {round(metrics['Forward P/E'], 1)}x |")
    lines.append(f"| Market Cap | {format_large_number(metrics['Market Cap'])} |")
    lines.append(f"| EV / EBITDA | {round(metrics['EV / EBITDA'], 1)}x |")
    lines.append(f"| Price to Book | {round(metrics['Price to Book'], 1)}x |\n")

    # profitability
    lines.append("## Profitability\n")
    lines.append("| Metric | Value |")
    lines.append("|---|---|")
    lines.append(f"| Gross Margin | {format_percentage(metrics['Gross Margin'])} |")
    lines.append(f"| Operating Margin | {format_percentage(metrics['Operating Margin'])} |")
    lines.append(f"| Profit Margin | {format_percentage(metrics['Profit Margin'])} |")
    lines.append(f"| Return on Equity | {format_percentage(metrics['Return on Equity'])} |")
    lines.append(f"| Return on Assets | {format_percentage(metrics['Return on Assets'])} |\n")

    # financial health
    lines.append("## Financial Health\n")
    lines.append("| Metric | Value |")
    lines.append("|---|---|")
    lines.append(f"| Total Debt | {format_large_number(metrics['Total Debt'])} |")
    lines.append(f"| Total Cash | {format_large_number(metrics['Total Cash'])} |")
    lines.append(f"| Debt to Equity | {round(metrics['Debt to Equity'], 1)} |")
    lines.append(f"| Current Ratio | {round(metrics['Current Ratio'], 1)} |")
    lines.append(f"| Quick Ratio | {round(metrics['Quick Ratio'], 1)} |\n")

    # growth
    lines.append("## Growth\n")
    lines.append("| Metric | Value |")
    lines.append("|---|---|")
    lines.append(f"| Revenue Growth | {format_percentage(metrics['Revenue Growth'])} |")
    lines.append(f"| Earnings Growth | {format_percentage(metrics['Earnings Growth'])} |")
    lines.append(f"| Earnings Q Growth | {format_percentage(metrics['Earnings Quarterly Growth'])} |")
    lines.append(f"| Free Cash Flow | {format_large_number(metrics['Free Cash Flow'])} |\n")

    lines.append("---\n")

    # ai analysis
    lines.append("## AI Analysis _(claude-sonnet-4-5)_\n")

    lines.append("### Segment Breakdown\n")
    for s in analysis['segments']:
        lines.append(f"- {s}")
    lines.append("")

    lines.append("### Competitive Moat\n")
    lines.append(f"{analysis['moat']}\n")

    lines.append("### Risk Factors\n")
    for r in analysis['risks']:
        lines.append(f"- ▲ {r}")
    lines.append("")

    lines.append("### Red Flags\n")
    for f in analysis['red_flags']:
        lines.append(f"- ✗ {f}")
    lines.append("")

    lines.append("---\n")

    # verdict
    lines.append(f"## Verdict  {verdict_emoji} `{verdict}`\n")
    lines.append(f"{analysis['verdict_reason']}\n")

    lines.append("---\n")
    lines.append("_Not financial advice · Bagels v1_")

    with open(filename, "w") as f:
        f.write("\n".join(lines))

    return filename

if __name__ == "__main__":
    from fetcher import get_metrics
    from sec_fetcher import get_10k_text
    from chunker import split_into_chunks, embed_and_store
    from analyst import analyze

    ticker = "AAPL"
    metrics = get_metrics(ticker)
    text = get_10k_text(ticker)
    chunks = split_into_chunks(text)
    embed_and_store(chunks, ticker)
    analysis = analyze(ticker, metrics)

    filename = export_report(ticker, metrics, analysis)
    print(f"Report saved to {filename}")