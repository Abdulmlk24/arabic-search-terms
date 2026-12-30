"""Arabic word matching for short queries. Keep the original text for display."""

import re
import unicodedata
from typing import AbstractSet, FrozenSet

_MARKS = re.compile(r"[\u0610-\u061a\u064b-\u065f\u0670\u0640]")
_WORDS = re.compile(r"[^\W_]+")
_FOLD = str.maketrans("أإآٱى٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "ااااي01234567890123456789")


def terms(text: str, *, fold_ta: bool = False) -> FrozenSet[str]:
    """Return distinct search terms. Preserve the definite article and short words."""
    text = unicodedata.normalize("NFC", text).casefold()
    text = _MARKS.sub("", text).translate(_FOLD)
    if fold_ta:
        text = text.replace("ة", "ه")
    return frozenset(_WORDS.findall(text))


def coverage(query: AbstractSet[str], document: AbstractSet[str]) -> float:
    """Fraction of distinct query terms in the document, or zero for an empty query."""
    return len(query & document) / len(query) if query else 0.0
