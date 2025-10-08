#!/usr/bin/env python3
import sys
import datetime
import os
from pathlib import Path

def is_weekend(date):
    return date.weekday() >= 5  # Saturday=5, Sunday=6

def get_china_trading_calendar(exchange='XSHG'):
    """
    Get Chinese trading calendar using exchange_calendars library

    Supported exchanges:
    - XSHG: Shanghai Stock Exchange (default)
    - XSES: Shenzhen Stock Exchange (same calendar as Shanghai)
    - XHKG/HKEX: Hong Kong Stock Exchange (different holidays)
    - SSE: Shanghai Stock Exchange (alias for XSHG)

    Note: Shanghai and Shenzhen exchanges share the same mainland Chinese
    trading calendar and holidays.
    """
    # Map mainland Chinese exchanges to Shanghai calendar for consistency
    exchange_mapping = {
        'XSHG': 'XSHG',  # Shanghai Stock Exchange
        'XSES': 'XSHG',  # Shenzhen Stock Exchange -> Use Shanghai calendar
        'SSE':  'XSHG',  # Shanghai Stock Exchange alias
        'XHKG': 'XHKG',  # Hong Kong Stock Exchange (different calendar)
        'HKEX': 'XHKG',  # Hong Kong Stock Exchange alias
    }

    # Normalize exchange code
    normalized_exchange = exchange_mapping.get(exchange.upper(), 'XSHG')

    try:
        from exchange_calendars import get_calendar
        return get_calendar(normalized_exchange)
    except ImportError:
        print("Error: exchange_calendars library not installed", file=sys.stderr)
        print("Install with: pip install -r requirements.txt", file=sys.stderr)
        return None
    except Exception as e:
        print(f"Error loading calendar for {normalized_exchange}: {e}", file=sys.stderr)
        return None

def is_china_trading_day(date, exchange='XSHG'):
    """
    Check if date is a Chinese trading day using financial calendar library

    Args:
        date: datetime.date to check
        exchange: Exchange code (default: XSHG for Shanghai)

    Returns:
        bool: True if trading day, False otherwise

    Note: Both Shanghai (XSHG) and Shenzhen (XSES) use the same mainland Chinese
    trading calendar. Hong Kong (XHKG) has different holidays.
    """
    # Get exchange from environment variable if set
    env_exchange = os.getenv('CHINA_EXCHANGE', 'XSHG')
    exchange = env_exchange if env_exchange else exchange

    # Warn if using Hong Kong exchange for mainland Chinese trading
    if exchange.upper() in ['XHKG', 'HKEX']:
        print(f"Warning: Using {exchange} (Hong Kong) exchange which has different holidays than mainland China", file=sys.stderr)
        print(f"For mainland Chinese trading, use XSHG or XSES", file=sys.stderr)

    calendar = get_china_trading_calendar(exchange)
    if calendar is None:
        # Fallback to basic weekend check if library not available
        return not is_weekend(date)

    try:
        # Convert date to pandas Timestamp if needed
        import pandas as pd
        if isinstance(date, datetime.date):
            date = pd.Timestamp(date)

        # Check if the market is open on this date using correct API
        try:
            return calendar.is_session(date)
        except AttributeError:
            # Alternative method: check if date exists in sessions
            sessions = calendar.sessions_in_range(start_date=date, end_date=date)
            return len(sessions) > 0
    except Exception as e:
        print(f"Error checking trading day: {e}", file=sys.stderr)
        # Fallback to weekend check
        return not is_weekend(date)

def get_trading_days_range(start_date, end_date, exchange='XSHG'):
    """Get all trading days in a date range"""
    calendar = get_china_trading_calendar(exchange)
    if calendar is None:
        return []

    try:
        import pandas as pd
        if isinstance(start_date, datetime.date):
            start_date = pd.Timestamp(start_date)
        if isinstance(end_date, datetime.date):
            end_date = pd.Timestamp(end_date)

        schedule = calendar.schedule(start_date=start_date, end_date=end_date)
        return schedule.index.tolist()
    except Exception as e:
        print(f"Error getting trading days range: {e}", file=sys.stderr)
        return []

def main():
    today = datetime.date.today()

    # Check using Chinese trading calendar library
    if is_china_trading_day(today):
        print("China Trading day - execute tasks")
        sys.exit(0)
    else:
        print("Not a China Trading day (weekend or holiday)")
        sys.exit(1)

if __name__ == "__main__":
    main()