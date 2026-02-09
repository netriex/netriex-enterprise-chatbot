from datetime import datetime, timedelta

def get_last_30_days_spend(user_id: str) -> float:
    # TODO: replace with real fintech API call
    return 12450.75

def list_recent_transactions(user_id: str):
    # TODO: replace with real fintech API call
    return [
        {"date": "2026-01-10", "amount": 1200.50, "status": "SUCCESS"},
        {"date": "2026-01-15", "amount": 3200.00, "status": "FAILED"},
    ]

def get_customer_ids(user_id: str):
    return {
        "user_id": user_id,
        "customer_id": "CUST-987654"
    }
