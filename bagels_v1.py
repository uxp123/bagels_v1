import sys
import os

os.environ["TOKENIZERS_PARALLELISM"] = "false"
os.environ["TRANSFORMERS_VERBOSITY"] = "error"
os.environ["HF_HUB_DISABLE_PROGRESS_BARS"] = "1"

import warnings
warnings.filterwarnings("ignore")

import logging
logging.disable(logging.CRITICAL)

from rich.progress import Progress, SpinnerColumn, TextColumn
from fetcher import get_metrics
from sec_fetcher import get_10k_text
from chunker import split_into_chunks, embed_and_store
from analyst import analyze
from renderer import render_report, render_analysis, console
from exporter import export_report

if len(sys.argv) < 2:
    print("Usage: python bagels_v1.py <ticker>")
    print("Example: python bagels_v1.py AAPL")

else:
    bagel = """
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
    """

    console.print(f"[yellow]{bagel}[/yellow]")

    ticker_symbol = sys.argv[1]

    with Progress(SpinnerColumn(), TextColumn("{task.description}")) as progress:
        task1 = progress.add_task("Fetching financial metrics...", total=None)
        metrics = get_metrics(ticker_symbol)

        if metrics is None:
            print(f"Ticker '{ticker_symbol}' not found")
        else:
            progress.update(task1, description="[green]Fetching financial metrics...     done[/green]", completed=True)

            task2 = progress.add_task("Fetching SEC 10-K filing...", total=None)
            text = get_10k_text(ticker_symbol)
            progress.update(task2, description="[green]Fetching SEC 10-K filing...       done[/green]", completed=True)

            task3 = progress.add_task("Running RAG + LLM analysis...", total=None)
            chunks = split_into_chunks(text)
            embed_and_store(chunks, ticker_symbol)
            analysis = analyze(ticker_symbol, metrics)
            progress.update(task3, description="[green]Running RAG + LLM analysis...     done[/green]", completed=True)

    if metrics:
        console.print()
        render_report(metrics)
        render_analysis(analysis)

    if "--export" in sys.argv:
        filename = export_report(ticker_symbol, metrics, analysis)
        console.print(f"\n[green]Report saved to {filename}[/green]\n")