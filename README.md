# Binance Futures Trading Bot (Testnet)

## Overview

This project is a command-line trading bot built in Python for the Binance Futures Testnet. It was developed as part of a Python Developer internship assignment.

The application allows users to place Market and Limit orders using the Binance Futures Testnet API. The project focuses on writing clean, modular code with proper input validation, logging, and exception handling.

## Features

- Place Market orders
- Place Limit orders
- Supports BUY and SELL orders
- Command-line interface using Typer
- Input validation before placing orders
- Logging of requests, responses, and errors
- Environment variables for API credentials
- Modular project structure

## Project Structure

```
trading-bot-binance/
│
├── bot/
│   ├── client.py
│   ├── config.py
│   ├── constants.py
│   ├── exceptions.py
│   ├── logging_config.py
│   ├── orders.py
│   ├── validators.py
│   └── __init__.py
│
├── logs/
├── cli.py
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd trading-bot-binance
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root and add:

```env
BINANCE_API_KEY=your_api_key
BINANCE_SECRET_KEY=your_secret_key
BASE_URL=https://testnet.binancefuture.com
```

The `.env` file is ignored by Git to keep API credentials secure.

## Running the Project

Market Order

```bash
py cli.py --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.001
```

Limit Order

```bash
py cli.py --symbol BTCUSDT --side BUY --order-type LIMIT --quantity 0.001 --price 50000
```

## Logging

The application stores logs for:

- Order requests
- Order responses
- Successful operations
- Validation errors
- API and network exceptions

Log files are saved inside the `logs` directory.

## Technologies Used

- Python 3
- Typer
- python-binance
- Pydantic Settings
- python-dotenv

## Assumptions

- Binance Futures Testnet account and API keys are already created.
- Testnet funds are available before placing orders.
- Internet connection is required to communicate with the Binance Testnet API.

## Future Improvements

Some features that can be added in the future are:

- Cancel existing orders
- View open orders
- Check account balance
- Support additional order types
- Interactive menu-based CLI