"""Simple answer analysis and scoring utilities.

This module performs a heuristic analysis of an interview answer and
produces per-category scores and notes. The scoring is rule-based and
intended for educational/demonstration purposes.
"""
import re
from chatbot.nlp import preprocess


def _word_count(text):
    return len(preprocess(text))


def analyze_answer(answer, question):
    """Return analysis dict with simple scores and notes.

    - confidence_score: based on assertive words and length
    - communication_score: based on length, sentence structure
    - technical_score: based on presence of keywords
    - notes: human-readable suggestions
    """
    text = answer or ""
    wc = _word_count(text)

    # Confidence heuristics
    confidence = 5
    if "I" in text:
        confidence += 1
    if any(w in text.lower() for w in ["confident", "certainly", "sure"]):
        confidence += 1
    if any(w in text.lower() for w in ["maybe", "kind of", "might"]):
        confidence = max(1, confidence - 2)

    # Communication score (based on length)
    communication = 5
    if wc > 40:
        communication = 8
    elif wc > 20:
        communication = 7
    elif wc < 5:
        communication = 3

    # Technical score (simple - bonus for technical keywords)
    technical = 5
    tech_keywords = ["react", "node", "python", "java", "database", "api", "system", 
                     "algorithm", "optimization", "architecture", "performance", "design"]
    if any(k in text.lower() for k in tech_keywords):
        technical = 7
    if wc > 30 and any(k in text.lower() for k in tech_keywords):
        technical = 9

    # Normalize to 0-10
    confidence_score = min(10, max(1, confidence))
    communication_score = min(10, max(1, communication))
    technical_score = min(10, max(1, technical))
    overall_score = int((confidence_score + communication_score + technical_score) / 3)

    # Generate notes
    notes = []
    if wc < 10:
        notes.append("Answer is short. Try to expand with examples.")
    if communication_score < 5:
        notes.append("Improve clarity and structure of your answer.")
    if technical_score < 6:
        notes.append("Include more technical details and keywords.")
    if not notes:
        notes.append("Great answer! Well structured and confident.")

    return {
        'word_count': wc,
        'confidence_score': confidence_score,
        'communication_score': communication_score,
        'technical_score': technical_score,
        'overall_score': overall_score,
        'notes': ' '.join(notes)
    }
