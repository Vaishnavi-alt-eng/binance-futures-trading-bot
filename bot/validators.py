from bot.constants import VALID_ORDER_TYPES, VALID_SIDES
from bot.exceptions import ValidationError


def validate_symbol(symbol: str) -> str:
    """
    Validate and normalize the trading symbol.
    """
    symbol = symbol.strip().upper()

    if not symbol:
        raise ValidationError("Symbol cannot be empty.")

    return symbol


def validate_side(side: str) -> str:
    """
    Validate order side.
    """
    side = side.strip().upper()

    if side not in VALID_SIDES:
        raise ValidationError(
            f"Side must be one of: {', '.join(VALID_SIDES)}"
        )

    return side


def validate_order_type(order_type: str) -> str:
    """
    Validate order type.
    """
    order_type = order_type.strip().upper()

    if order_type not in VALID_ORDER_TYPES:
        raise ValidationError(
            f"Order type must be one of: {', '.join(VALID_ORDER_TYPES)}"
        )

    return order_type


def validate_quantity(quantity: float) -> float:
    """
    Validate order quantity.
    """
    if quantity <= 0:
        raise ValidationError(
            "Quantity must be greater than zero."
        )

    return quantity


def validate_price(price: float | None, order_type: str):
    """
    Validate price for LIMIT orders.
    """
    if order_type == "LIMIT":

        if price is None:
            raise ValidationError(
                "Price is required for LIMIT orders."
            )

        if price <= 0:
            raise ValidationError(
                "Price must be greater than zero."
            )

    return price