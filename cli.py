@app.command()
def place_order(
    symbol: str = typer.Option(..., help="Trading symbol (e.g. BTCUSDT)"),
    side: str = typer.Option(..., help="BUY or SELL"),
    order_type: str = typer.Option(..., help="MARKET or LIMIT"),
    quantity: float = typer.Option(..., help="Order quantity"),
    price: float = typer.Option(None, help="Price (required for LIMIT)"),
):
    """
    Place an order on Binance Futures Testnet.
    """

    try:
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        order_type = validate_order_type(order_type)
        quantity = validate_quantity(quantity)
        price = validate_price(price, order_type)

        result = service.place_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price,
        )

        typer.echo("\n" + "=" * 50)
        typer.echo("      BINANCE FUTURES TRADING BOT")
        typer.echo("=" * 50)
        typer.echo("\n ORDER PLACED SUCCESSFULLY\n")

        typer.echo("Order Summary")
        typer.echo("-" * 50)
        typer.echo(f"Symbol        : {result['symbol']}")
        typer.echo(f"Side          : {result['side']}")
        typer.echo(f"Order Type    : {result['type']}")
        typer.echo(f"Quantity      : {result['executedQty'] if result['executedQty'] != '0.0000' else quantity}")

        typer.echo("\nResponse")
        typer.echo("-" * 50)
        typer.echo(f"Order ID      : {result['orderId']}")
        typer.echo(f"Status        : {result['status']}")
        typer.echo(f"Executed Qty  : {result['executedQty']}")
        typer.echo(f"Average Price : {result['avgPrice'] or 'N/A'}")

        typer.echo("\n" + "=" * 50)

    except TradingBotError as e:
        typer.secho(f"\n Error: {e}", fg=typer.colors.RED)


if __name__ == "__main__":
    app()