import typer
from rich.console import Console
from rich.panel import Panel

from .utils import clean_text, normalize_price
from .logic import analyze_purchase, decide

app = typer.Typer()
console = Console()


@app.command()
def evaluate(
    product: str = typer.Option(..., prompt="📦 Product"),
    price_str: str = typer.Option(..., prompt="💰 Price"),
    reason: str = typer.Option(..., prompt="🤔 Why do you want it?")
):
    product = clean_text(product)
    reason = clean_text(reason)
    price, currency = normalize_price(price_str)

    console.print(
        f"\n[bold blue]Analyzing:[/bold blue] {product} @ {currency}{price}\n"
    )

    try:
        result = analyze_purchase(product, reason, price)
        decision, score = decide(result)
    except Exception as e:
        console.print("[bold red]Error:[/bold red] Analysis failed.")
        console.print(f"[dim]{e}[/dim]")
        raise typer.Exit(code=1)

    color = {"BUY": "green", "WAIT": "yellow", "SKIP": "red"}[decision]

    console.print(
        Panel.fit(
            f"[bold {color}]{decision}[/bold {color}]\n\n"
            f"Score: {score}/100\n\n"
            f"{result['advice']}",
            title="Final Recommendation",
            border_style=color,
        )
    )


if __name__ == "__main__":
    app()
