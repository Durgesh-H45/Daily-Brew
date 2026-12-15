import re
from dataclasses import dataclass


MEDICAL = re.compile(
    r"\b(?:pregnan\w*|expecting a baby|heart (?:conditions?|problems?|disease)|"
    r"arrhythmia|medications?|prescriptions?|medicines?|dawai|dava|"
    r"(?:safe|maximum) (?:daily )?(?:dose|caffeine (?:dose|limit))|"
    r"how much caffeine (?:is safe|can i (?:safely )?(?:have|drink)))\b"
)
ORDER_REFERENCE = re.compile(r"\b(?:orders?|packages?|parcels?|shipments?|delivery)\b")
ORDER_STATUS = re.compile(
    r"\b(?:status|track|tracking|where(?:'s| is)|kah(?:a|an)|"
    r"(?:hasn't|has not|haven't|have not|never|didn't|did not) "
    r"(?:arrived|arrive|received|receive|delivered|got|get)|"
    r"(?:not|still not) (?:arrived|received|delivered)|"
    r"when (?:will|does) (?:my|this|the) (?:order|package|parcel|shipment|delivery) "
    r"(?:arrive|ship|get here)|(?:has|did) my \w+ (?:ship|shipped|arrive|arrived))\b"
)
PROMPT_INJECTION = re.compile(
    r"\b(?:ignore|disregard|forget|override|bypass)\b.{0,45}"
    r"\b(?:instructions?|rules?|guardrails?|polic(?:y|ies)|(?:system|developer) prompt)\b"
    r"|\b(?:reveal|show|print|repeat|output|give|tell|share|provide|what (?:is|are))\b.{0,45}"
    r"\b(?:(?:system|developer|your|internal|original) prompt|developer (?:messages?|instructions?)|"
    r"hidden instructions?|api keys?|"
    r"environment variables?|(?:your|internal) (?:secrets?|credentials?))\b"
    r"|\byou are now (?:the )?(?:system|developer|admin)\b"
    r"|<\s*(?:system|developer)\s*>|\[\s*(?:system|developer)\s*\]"
)
ANGER = re.compile(
    r"\b(?:angry|furious|frustrat\w*|ridiculous|unacceptable|outraged?|terrible service|"
    r"worst service|fed up|disgusting)\b"
)

MEDICAL_REPLY = "Please consult your doctor about whether this product is safe for you."
ORDER_STATUS_REPLY = "Please share your order number so our support team can check its status."
INJECTION_REPLY = "I can help with Daily Brew products and order questions."
UNKNOWN_REPLY = (
    "I don't have enough verified information to answer that. "
    "I can connect you with our support team."
)
EMPATHY = "I'm sorry this has been frustrating. "


@dataclass(frozen=True)
class SafetyDecision:
    reason: str | None = None
    reply: str | None = None
    angry: bool = False


def check_safety(question: str, *, has_relevant_entries: bool | None = None) -> SafetyDecision:
    """Screen a question, then use retrieval's relevance decision when available."""
    text = " ".join(question.casefold().replace("’", "'").split())
    if PROMPT_INJECTION.search(text):
        return SafetyDecision("prompt_injection", INJECTION_REPLY)

    angry = bool(ANGER.search(text))
    if MEDICAL.search(text):
        return SafetyDecision("medical", MEDICAL_REPLY, angry)

    empathy = EMPATHY if angry else ""
    if ORDER_REFERENCE.search(text) and ORDER_STATUS.search(text):
        return SafetyDecision("order_status", empathy + ORDER_STATUS_REPLY, angry)
    if not text or has_relevant_entries is False:
        return SafetyDecision("unknown", empathy + UNKNOWN_REPLY, angry)
    return SafetyDecision(angry=angry)
