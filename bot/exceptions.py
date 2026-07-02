class TradingBotError(Exception):
    """Base exception for the trading bot."""
    pass


class ValidationError(TradingBotError):
    """Raised when user input is invalid."""
    pass


class BinanceAPIError(TradingBotError):
    """Raised when Binance API returns an error."""
    pass


class NetworkError(TradingBotError):
    """Raised when a network request fails."""
    pass