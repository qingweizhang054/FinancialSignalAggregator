from datetime import datetime, UTC
import random

def get_signal(symbol: str) -> dict:
    """
    Generates a mock financial signal for a given symbol.
    The timestamp is generated using timezone-aware UTC datetime.
    """
    return {
        "symbol": symbol,
        "price": round(random.uniform(100.0, 200.0), 2),
        "volume": random.randint(1000, 10000),
        "timestamp": datetime.now(UTC).isoformat()
    }
