from typing import Final


class IntentService:
    """
    Detects the user's intent based on simple keyword matching.
    """

    PRODUCT_KEYWORDS: Final = (
        "product",
        "price",
        "cost",
        "available",
        "stock",
        "show",
    )

    TRACK_ORDER_KEYWORDS: Final = (
        "track",
        "status",
        "delivery",
    )

    ORDER_KEYWORDS: Final = (
        "order",
        "buy",
        "purchase",
    )

    GREETING_KEYWORDS: Final = (
        "hi",
        "hello",
        "hey",
    )

    def detect_intent(self, message: str) -> str:
        """
        Classify a user message into one of the supported intents.
        """

        normalized_message = message.lower().strip()

        if any(
            keyword in normalized_message
            for keyword in self.PRODUCT_KEYWORDS
        ):
            return "PRODUCT"

        if any(
            keyword in normalized_message
            for keyword in self.TRACK_ORDER_KEYWORDS
        ):
            return "TRACK_ORDER"

        if any(
            keyword in normalized_message
            for keyword in self.ORDER_KEYWORDS
        ):
            return "ORDER"

        if any(
            keyword in normalized_message
            for keyword in self.GREETING_KEYWORDS
        ):
            return "GREETING"

        return "RAG"


intent_service = IntentService()