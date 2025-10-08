#!/bin/bash
# This script only runs if is_trading_day.py returns 0

echo "=== Starting Trading Tasks $(date) ==="

# Your trading tasks here
echo "Running market analysis..."
# python market_analysis.py

echo "Downloading stock data..."
# python download_stocks.py

echo "Executing trading algorithm..."
# python trading_bot.py

echo "=== Trading Tasks Completed $(date) ==="