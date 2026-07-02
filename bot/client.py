from binance.client import Client
from binance.exceptions import BinanceAPIException

from bot.config import settings
from bot.exceptions import BinanceAPIError, NetworkError
from bot.logging_config import logger


class BinanceClient:
    """
    Wrapper around the Binance Futures client.
    Responsible only for communicating with Binance.
    """

    def __init__(self):
        try:
            self.client = Client(
                api_key=settings.BINANCE_API_KEY,
                api_secret=settings.BINANCE_SECRET_KEY,
                testnet=True,
            )

            logger.info("Binance client initialized successfully.")

        except Exception as e:
            logger.exception("Failed to initialize Binance client.")
            raise NetworkError(str(e)) from e

    def test_connection(self) -> bool:
        """
        Test the Binance Futures API connection.
        """
        try:
            self.client.futures_account()

            logger.info("Successfully connected to Binance Futures Testnet.")

            return True

        except BinanceAPIException as e:
            logger.exception("Binance API error while testing connection.")
            raise BinanceAPIError(str(e)) from e

        except Exception as e:
            logger.exception("Network error while testing connection.")
            raise NetworkError(str(e)) from e

    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: float | None = None,
    ) -> dict:
        """
        Place a Futures order on Binance Testnet.
        """

        try:
            order_data = {
                "symbol": symbol,
                "side": side,
                "type": order_type,
                "quantity": quantity,
            }

            if order_type == "LIMIT":
                order_data["price"] = price
                order_data["timeInForce"] = "GTC"

            logger.info(f"Order Request: {order_data}")

            response = self.client.futures_create_order(**order_data)

            logger.info(
                f"Order placed successfully. Order ID: {response.get('orderId')}"
            )

            return response

        except BinanceAPIException as e:
            logger.exception("Binance API error while placing order.")
            raise BinanceAPIError(str(e)) from e

        except Exception as e:
            logger.exception("Network error while placing order.")
            raise NetworkError(str(e)) from e