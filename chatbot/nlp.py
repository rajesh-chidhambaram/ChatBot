"""Simple NLP utilities: preprocessing and similarity helpers.

This module uses lightweight techniques: tokenization, stopword removal,
and difflib SequenceMatcher for basic similarity matching. No external APIs.
"""
import re
from difflib import SequenceMatcher

# Lightweight stopwords list
STOPWORDS = {
    'the', 'is', 'at', 'which', 'on', 'a', 'an', 'and', 'or', 'in', 'to', 'for',
    'of', 'by', 'with', 'that', 'this', 'it', 'as', 'are', 'be'
}


def preprocess(text):
    """Lowercase, remove non-alphanum, and return tokens without stopwords."""
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", ' ', text)
    tokens = [t for t in text.split() if t and t not in STOPWORDS]
    return tokens


def jaccard_similarity(a_tokens, b_tokens):
    """Simple Jaccard similarity between two token lists."""
    set_a = set(a_tokens)
    set_b = set(b_tokens)
    if not set_a and not set_b:
        return 1.0
    inter = set_a.intersection(set_b)
    union = set_a.union(set_b)
    return len(inter) / len(union)


def sequence_similarity(a, b):
    """Fallback similarity using difflib SequenceMatcher on raw strings."""
    return SequenceMatcher(None, a, b).ratio()
