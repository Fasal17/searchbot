#!/usr/bin/env python3
from ddgs import DDGS
from rich.console import Console
from rich.markdown import Markdown
import textwrap

console = Console()

def search_duckduckgo(query):
    """Search DuckDuckGo for a query and return summarized text."""
    with DDGS() as ddgs:
        results = ddgs.text(query, max_results=5)
        return [r["body"] for r in results]

def summarize_results(results):
    """Make a short readable summary of results."""
    combined = " ".join(results)
    sentences = combined.split(".")
    summary = ". ".join(sentences[:5]) + "."
    return textwrap.fill(summary, width=100)

def main():
    console.print("[bold cyan]🔍 Simple Search Bot (DuckDuckGo)[/bold cyan]")
    console.print("Type 'exit' to quit.\n")

    while True:
        query = console.input("[bold green]Enter your question ➤ [/bold green]")
        if query.lower() == "exit":
            console.print("[bold yellow]👋 Goodbye![/bold yellow]")
            break

        console.print(f"\n[bold blue]Searching for:[/bold blue] {query}\n")
        results = search_duckduckgo(query)

        if not results:
            console.print("[bold red]No results found.[/bold red]\n")
            continue

        summary = summarize_results(results)
        console.print(Markdown(f"**Summary:**\n{summary}\n"))
        console.print("-" * 80)

if __name__ == "__main__":
    main()
