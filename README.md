# Binance Futures Trading Bot (Testnet)

A Python command-line interface (CLI) for placing orders on the Binance Futures Testnet.

## Features
- **Order Types**: Market and Limit orders.
- **Sides**: Buy and Sell.
- **Safety**: Input validation and error handling.
- **Logging**: Detailed logs in `trading_bot.log`.
- **Formatting**: Beautiful CLI output using `rich`.

## Setup

1. **Clone/Download the repository**.
2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Configure Credentials**:
   - Rename `.env.example` to `.env`:
     ```bash
     mv .env.example .env  # or rename manually
     ```
   - Edit `.env` and add your Binance Futures Testnet API Key and Secret.
     - Get keys here: [https://testnet.binancefuture.com](https://testnet.binancefuture.com)

## Usage

Run the bot using  `python cli.py`.

### Place a MARKET Order
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.001
```

### Place a LIMIT Order
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --qty 0.001 --price 90000
```

### Help
```bash
python cli.py --help
```

## Project Structure
```text
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
├── cli.py
├── requirements.txt
├── .env.example
└── README.md
```
