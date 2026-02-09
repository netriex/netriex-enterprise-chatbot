from app.services.llm_service import LLMService
from app.services.rag_service import RAGService
from app.services.session_service import SessionService
from app.core.domain_policy import CLIENT_DOMAIN_POLICY
from app.core.logger import logger
from typing import Optional

from app.services.intent_router import detect_intent
from app.services.action_router import route_action, execute_action
from app.core.actions import ALLOWED_ACTIONS
from app.core.domain_policy import CLIENT_DOMAIN_POLICY
from app.core.intents import DOCUMENT_QUERY, ACTION_QUERY, FORBIDDEN_QUERY

from app.core.handoff import HANDOFF_MESSAGE
from app.services.analytics_service import log_event



class ChatService:
    def __init__(self, client_id: str, user_id: str, session_id: str):
        self.client_id = client_id

        self.llm = LLMService()
        self.rag = RAGService(client_id)
        self.session = SessionService(client_id, user_id, session_id)

        self.policy = CLIENT_DOMAIN_POLICY.get(client_id)

        logger.info(
            "ChatService initialized",
            extra={"client_id": client_id, "user_id": user_id, "session_id": session_id}
        )

    # ---------- Domain & Category ----------

    def _is_query_in_domain(self, msg: str) -> bool:
        if not self.policy:
            return False

        allowed_topics = self.policy.get("allowed_topics", [])
        return any(topic in msg for topic in allowed_topics)

    def _detect_category(self, msg: str) -> Optional[str]:
        CATEGORY_KEYWORDS = {
            "troubleshooting": ("login", "sign in", "auth", "password"),
            "billing": ("payment", "billing", "invoice", "refund"),
            "services": ("service", "offer", "provide"),
        }

        for category, keywords in CATEGORY_KEYWORDS.items():
            if any(word in msg for word in keywords):
                return category

        return None

    # ---------- Prompt Construction ----------

    def _build_prompt(self, history: list[dict], context: str) -> str:
        history_text = "\n".join(
            f"{m['role']}: {m['content']}" for m in history
        )

        return f"""
You are a professional enterprise support assistant.

Conversation so far:
{history_text}

Knowledge context:
{context}

Instructions:
- Answer only using the provided context
- If the answer is not present, clearly say you don't know
- Be concise, professional, and accurate
""".strip()

    # ---------- Main Entry ----------

    def handle_message(self, message: str) -> str:
        # Save user message
        self.session.add_message("user", message)

        policy = CLIENT_DOMAIN_POLICY.get(self.rag.client_id)
        intent = detect_intent(message)

        #0 Handoff
        if self.session.get_refusal_count() >= 2:
            return HANDOFF_MESSAGE

        # 1) FORBIDDEN
        if intent == FORBIDDEN_QUERY:
            return "For security reasons, I can’t help with that request."

        # 2) ACTION (API-backed)
        if intent == ACTION_QUERY:
            action = route_action(message)
            if not action or action not in ALLOWED_ACTIONS:
                return "I can’t perform that action right now."

            result = execute_action(action, self.session.user_id)

            # LLM ONLY formats verified data
            prompt = f"""
    You are a fintech support agent.
    Format the verified data below clearly.
    Do not add any new information.

    Verified Data:
    {result}
    """
            reply = self.llm.generate_reply(prompt)
            self.session.add_message("assistant", reply)
            return reply

        # 3) DOCUMENT (RAG-backed)
        if intent == DOCUMENT_QUERY:
            category = self.detect_category(message)
            context = self.rag.retrieve_context(message, category)

            if not context.strip():
                return (
                    "I couldn’t find this in our official documents. "
                    "Please contact customer support."
                )

            prompt = f"""
    You are a restricted fintech support chatbot.
    Answer ONLY using the context below.
    If the answer is not present, say you don’t know.

    Context:
    {context}

    Question:
    {message}
    """
            reply = self.llm.generate_reply(prompt)
            self.session.add_message("assistant", reply)
            return reply

        # 4) UNKNOWN
        return policy["refusal_message"]
