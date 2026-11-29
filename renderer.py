from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.columns import Columns
from rich import box
from formatter import format_percentage, format_large_number

console = Console()

def render_report(ticker):
    # Header
    console.print(Panel(
    f"[bold cyan]{ticker['Name']}[/bold cyan]  [dim]Stock Price: [green]${ticker['Stock Price']}[/green][/dim]",
    border_style="dim",
    expand=False
    ))

    # Valuation table
    valuation = Table(box=box.SIMPLE, show_header=False, padding=(0, 2))
    valuation.add_column(style="dim")
    valuation.add_column(justify="right")

    valuation.add_row("Trailing P/E", str(round(ticker['Trailing P/E'], 1)) + "x" if ticker['Trailing P/E'] != 'N/A' else 'N/A')
    valuation.add_row("Forward P/E",  str(round(ticker['Forward P/E'], 1))  + "x" if ticker['Forward P/E']  != 'N/A' else 'N/A')
    valuation.add_row("Market Cap",   format_large_number(ticker['Market Cap']))
    valuation.add_row("EV / EBITDA",  str(round(ticker['EV / EBITDA'], 1))  + "x" if ticker['EV / EBITDA']  != 'N/A' else 'N/A')
    valuation.add_row("Price to Book",str(round(ticker['Price to Book'], 1)) + "x" if ticker['Price to Book'] != 'N/A' else 'N/A')

    valuation_panel = Panel(valuation, title="[magenta]Valuation[/magenta]", border_style="dim")

    # Profitability table
    profitability = Table(box=box.SIMPLE, show_header=False, padding=(0, 2))
    profitability.add_column(style="dim")
    profitability.add_column(justify="right")

    profitability.add_row("Gross Margin",     format_percentage(ticker['Gross Margin']))
    profitability.add_row("Operating Margin", format_percentage(ticker['Operating Margin']))
    profitability.add_row("Profit Margin",    format_percentage(ticker['Profit Margin']))
    profitability.add_row("Return on Equity", format_percentage(ticker['Return on Equity']))
    profitability.add_row("Return on Assets", format_percentage(ticker['Return on Assets']))

    profitability_panel = Panel(profitability, title="[magenta]Profitability[/magenta]", border_style="dim")

    # Financial Health table
    financial = Table(box=box.SIMPLE, show_header=False, padding=(0, 2))
    financial.add_column(style="dim")
    financial.add_column(justify="right")

    financial.add_row("Total Debt",     format_large_number(ticker['Total Debt']))
    financial.add_row("Total Cash",     format_large_number(ticker['Total Cash']))
    financial.add_row("Debt to Equity", str(round(ticker['Debt to Equity'], 1)) if ticker['Debt to Equity'] != 'N/A' else 'N/A')
    financial.add_row("Current Ratio",  str(round(ticker['Current Ratio'], 1))  if ticker['Current Ratio']  != 'N/A' else 'N/A')
    financial.add_row("Quick Ratio",    str(round(ticker['Quick Ratio'], 1))     if ticker['Quick Ratio']    != 'N/A' else 'N/A')

    financial_panel = Panel(financial, title="[magenta]Financial Health[/magenta]", border_style="dim")

    # Growth table
    growth = Table(box=box.SIMPLE, show_header=False, padding=(0, 2))
    growth.add_column(style="dim")
    growth.add_column(justify="right")

    growth.add_row("Revenue Growth",    format_percentage(ticker['Revenue Growth']))
    growth.add_row("Earnings Growth",   format_percentage(ticker['Earnings Growth']))
    growth.add_row("Earnings Q Growth", format_percentage(ticker['Earnings Quarterly Growth']))
    growth.add_row("Free Cash Flow",    format_large_number(ticker['Free Cash Flow']))

    growth_panel = Panel(growth, title="[magenta]Growth[/magenta]", border_style="dim")

    # Print in 2x2 grid
    console.print(Columns([valuation_panel, profitability_panel]))
    console.print(Columns([financial_panel, growth_panel]))

    # Footer
    console.print("\n[dim]Not financial advice · Bagels v1 · Data via yfinance[/dim]\n", justify="center")



def render_analysis(analysis):
    console.print("\n[cyan bold]AI Analysis[/cyan bold]  [dim](claude-sonnet-4-5)[/dim]")
    console.rule(style="dim")

    # Segments
    segments_text = "\n".join([f"  • {s}" for s in analysis['segments']])
    console.print(Panel(segments_text, title="[cyan]Segment Breakdown[/cyan]", border_style="dim"))

    # Moat
    console.print(Panel(analysis['moat'], title="[cyan]Competitive Moat[/cyan]", border_style="dim"))

    # Risks
    risks_text = "\n".join([f"  [yellow]▲[/yellow] {r}" for r in analysis['risks']])
    console.print(Panel(risks_text, title=f"[yellow]Risk Factors  {len(analysis['risks'])} flagged[/yellow]", border_style="yellow"))

    # Red flags
    flags_text = "\n".join([f"  [red]✗[/red] {f}" for f in analysis['red_flags']])
    console.print(Panel(flags_text, title=f"[red]Red Flags  {len(analysis['red_flags'])} flagged[/red]", border_style="red"))

    # Verdict
    color = {"BUY": "green", "HOLD": "yellow", "SELL": "red"}[analysis['verdict']]
    verdict_text = f"{analysis['verdict_reason']}  [{color}]{analysis['verdict']}[/{color}]"
    console.print(Panel(verdict_text, title="[bold]Verdict[/bold]", border_style=color))

    # Footer
    console.print("\n[dim]─────────────────────────────[/dim]", justify="center")
    console.print("[dim]Not financial advice · Bagels v1 · Data via yfinance + SEC EDGAR[/dim]\n", justify="center")


if __name__ == "__main__":
    from fetcher import get_metrics
    from analyst import analyze
    from chunker import split_into_chunks, embed_and_store
    from sec_fetcher import get_10k_text

    metrics = get_metrics("AAPL")
    text = get_10k_text("AAPL")
    chunks = split_into_chunks(text)
    embed_and_store(chunks, "AAPL")
    analysis = analyze("AAPL", metrics)

    render_report(metrics)
    render_analysis(analysis)