# Binance Futures Testnet Trading Bot

## Overview
A Python CLI application that places Market and Limit orders on the Binance Futures Testnet.

## Features
- Market Orders
- Limit Orders
- BUY & SELL
- Command Line Interface
- Logging
- Input Validation
- Error Handling

## Requirements
- Python 3.x
- Binance Futures Testnet API Key

## Installation

```bash
pip install -r requirements.txt
```

## Configure

Create a `.env` file:

```
BINANCE_API_KEY=YOUR_API_KEY
BINANCE_SECRET_KEY=YOUR_SECRET_KEY
```

## Run Market Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

## Run Limit Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000
```