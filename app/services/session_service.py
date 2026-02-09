import os
import json
from datetime import datetime


class SessionService:
    def __init__(self, client_id: str, user_id: str, session_id: str):
        self.base_path = f"data/sessions/{client_id}/{user_id}"
        self.session_file = f"{self.base_path}/{session_id}.json"
        os.makedirs(self.base_path, exist_ok=True)

        if not os.path.exists(self.session_file):
            with open(self.session_file, "w") as f:
                json.dump([], f)

    def add_message(self, role: str, content: str):
        with open(self.session_file, "r") as f:
            history = json.load(f)

        history.append({
            "role": role,
            "content": content,
            "timestamp": datetime.utcnow().isoformat()
        })

        with open(self.session_file, "w") as f:
            json.dump(history, f, indent=2)

    def get_recent_history(self, limit: int = 6):
        with open(self.session_file, "r") as f:
            history = json.load(f)

        return history[-limit:]
    
    def get_refusal_count(self) -> int:
        history = self.get_recent_history(20)
        return sum(1 for m in history if m["role"] == "assistant" and "can’t" in m["content"])

