from app.services.action_service import (
    get_last_30_days_spend,
    list_recent_transactions,
    get_customer_ids
)

def route_action(message: str):
    msg = message.lower()

    if "last 30 days" in msg or "how much spent" in msg:
        return "get_last_30_days_spend"

    if "transactions" in msg or "orders" in msg:
        return "list_recent_transactions"

    if "customer id" in msg or "user id" in msg:
        return "get_customer_ids"

    return None

def execute_action(action_name: str, user_id: str):
    if action_name == "get_last_30_days_spend":
        return get_last_30_days_spend(user_id)

    if action_name == "list_recent_transactions":
        return list_recent_transactions(user_id)

    if action_name == "get_customer_ids":
        return get_customer_ids(user_id)

    return None
