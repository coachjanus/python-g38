import requests
from datetime import datetime, timedelta

API_BASE_URL = "https://api.frankfurter.dev/v2"

def get_current_rate(base: str, target: str) -> float:
    """Fetch the latest exchange rate."""
    url = f"{API_BASE_URL}/rate/{base}/{target}"
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()
    return data.get("rate")

def get_past_rate(base: str, target: str, days_ago: int = 7) -> float:
    """Fetch the exchange rate from a specific number of days ago."""
    past_date = datetime.now() - timedelta(days=days_ago)
    date_str = past_date.strftime("%Y-%m-%d")
    url = f"{API_BASE_URL}/rate/{base}/{target}?date={date_str}"
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()
    return data.get("rate")

def get_rate_comparison(base: str, target: str, days_ago: int = 7) -> dict:
    """Compare the current rate with a past rate."""
    current_rate = get_current_rate(base, target)
    past_rate = get_past_rate(base, target, days_ago)
    
    if not current_rate or not past_rate:
        return None
        
    diff = current_rate - past_rate
    pct_change = (diff / past_rate) * 100
    
    # Determine the emoji and sign based on the difference
    if diff > 0:
        indicator = "📈"
        sign = "+"
    elif diff < 0:
        indicator = "📉"
        sign = ""
    else:
        indicator = "➖"
        sign = ""
        
    return {
        "current_rate": current_rate,
        "past_rate": past_rate,
        "diff_abs": diff,
        "diff_pct": pct_change,
        "days_ago": days_ago,
        "indicator": indicator,
        "sign": sign
    }
