"""Small allowlist-based command router for BEKIUZ DICTATOR.

The router never executes commands. It only returns a fixed action identifier
for a small set of exact, normalized phrases.
"""
import re


def normalize_command(text: str) -> str:
    """Normalize whitespace and punctuation without fuzzy substring matching."""
    if not isinstance(text, str):
        return ""
    return " ".join(re.sub(r"[^\w\s]", " ", text.casefold()).split())


_COMMANDS = {
    "open_notepad": {
        "notepad", "open notepad", "notepad open",
        "bloknot", "bloknot och", "bloknotni och", "bloknot ochib ber",
        "bloknotni ochib ber",
    },
    "open_calculator": {
        "calculator", "open calculator", "calculator open",
        "kalkulyator", "kalkulyator och", "kalkulyatorni och",
        "kalkulyatorni ochib ber",
    },
    "open_browser": {
        "browser", "open browser", "browser open",
        "brauzer", "brauzerni och", "brauzer ochib ber",
        "internet", "internetni och",
    },
    "greet": {"salom", "hello", "привет"},
}

_LOOKUP = {
    phrase: action
    for action, phrases in _COMMANDS.items()
    for phrase in phrases
}


def resolve_command(text: str):
    """Return a fixed action ID, or None for an unrecognized phrase."""
    return _LOOKUP.get(normalize_command(text))
