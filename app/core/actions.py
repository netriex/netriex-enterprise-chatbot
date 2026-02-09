ALLOWED_ACTIONS = {
    "get_last_30_days_spend": {
        "description": "Get total spend of the user in last 30 days",
        "requires_auth": True
    },
    "list_recent_transactions": {
        "description": "List recent transactions for the user",
        "requires_auth": True
    },
    "get_customer_ids": {
        "description": "Get customer_id and user_id",
        "requires_auth": True
    }
}

FORBIDDEN_KEYWORDS = [
    "password", "pin", "cvv", "otp", "secret", "private key"
]
