import typer
from typing_extensions import Annotated
import os
from dotenv import load_dotenv
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.json import JSON
import logging

# Local imports
from bot.logging_config import setup_logging
from bot.orders import execute_order

# Initialize Typer and Rich Console
app = typer.Typer(help="Binance Futures Trading Bot CLI")
console = Console()

# Setup Logging
logger = setup_logging()

@app.command()
def order(
    symbol: Annotated[str, typer.Option("--symbol", "-s", help="Trading Symbol (e.g., BTCUSDT)")],
    side: Annotated[str, typer.Option("--side", help="Order Side (BUY/SELL)")],
    type: Annotated[str, typer.Option("--type", "-t", help="Order Type (MARKET/LIMIT)")],
    quantity: Annotated[float, typer.Option("--qty", "-q", help="Order Quantity")],
    price: Annotated[float, typer.Option("--price", "-p", help="Order Price (required for LIMIT)")] = None,
):
    """
    Place a new order on Binance Futures Testnet.
    """
    # Load Environment Variables
    load_dotenv()
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        console.print("[bold red]Error:[/bold red] API credentials not found. Please set BINANCE_API_KEY and BINANCE_API_SECRET in .env file.")
        raise typer.Exit(code=1)

    # Display Order Summary
    console.print(Panel(f"Placing Order: [bold cyan]{side} {symbol}[/bold cyan] | Type: [bold]{type}[/bold] | Qty: [bold]{quantity}[/bold] | Price: [bold]{price if price else 'Market'}[/bold]", title="Order Request"))

    # Execute Order
    result = execute_order(api_key, api_secret, symbol, side, type, quantity, price)

    if result["status"] == "success":
        data = result["data"]
        console.print("[bold green]Order Placed Successfully![/bold green]")
        
        # Display Response Details
        table = Table(show_header=True, header_style="bold magenta")
        table.add_column("Field")
        table.add_column("Value")
        
        table.add_row("Order ID", str(data.get('orderId')))
        table.add_row("Status", data.get('status'))
        table.add_row("Executed Qty", data.get('executedQty', '0'))
        table.add_row("Avg Price", data.get('avgPrice', '0'))
        
        console.print(table)
        logger.info(f"CLI Order Success: {data.get('orderId')}")
        
    else:
        console.print(f"[bold red]Order Failed:[/bold red] {result['message']}")
        logger.error(f"CLI Order Failure: {result['message']}")

if __name__ == "__main__":
    app()
