from bot.client import BinanceClient
from bot.logging_config import logger


class OrderService:
    """
    Service layer responsible for handling order operations.
    """

    def __init__(self):
        self.client = BinanceClient()

    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: float | None = None,
    ) -> dict:
        """
        Place an order and return a formatted response.
        """

        logger.info("========== ORDER REQUEST ==========")
        logger.info(f"Symbol      : {symbol}")
        logger.info(f"Side        : {side}")
        logger.info(f"Order Type  : {order_type}")
        logger.info(f"Quantity    : {quantity}")

        if price is not None:
            logger.info(f"Price       : {price}")

        response = self.client.place_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price,
        )

        result = {
            "orderId": response.get("orderId"),
            "status": response.get("status"),
            "executedQty": response.get("executedQty"),
            "avgPrice": response.get("avgPrice"),
            "symbol": response.get("symbol"),
            "side": response.get("side"),
            "type": response.get("type"),
        }

        logger.info(f"Order Success: {result}")

        return result