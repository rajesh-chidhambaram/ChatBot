"""Main rule-based chatbot logic.

Implements intent recognition via keyword matching and fallback similarity.
Responses are stored in JSON files under `data/`.
"""
import json
import os
from .nlp import preprocess, jaccard_similarity, sequence_similarity


class ChatBot:
    """Simple rule-based chatbot.

    - Loads intents from JSON and supports keyword matching.
    - If multiple intents match, selects highest score.
    - Falls back to similarity matching against sample patterns.
    """

    def __init__(self, data_folder='data'):
        self.data_folder = data_folder
        intents_path = os.path.join(data_folder, 'intents.json')
        with open(intents_path, 'r', encoding='utf-8') as f:
            self.intents = json.load(f)

    def match_intent(self, message):
        """Return best intent name and score for a message."""
        tokens = preprocess(message)
        best = (None, 0.0)

        # Keyword matching: check each intent's keywords
        for intent_name, intent_data in self.intents.items():
            keywords = intent_data.get('keywords', [])
            if not keywords:
                continue
            # compute token overlap
            overlap = 0
            for kw in keywords:
                kw_tokens = preprocess(kw)
                if set(kw_tokens).intersection(tokens):
                    overlap += 1
            score = overlap / max(len(keywords), 1)
            if score > best[1]:
                best = (intent_name, score)

        # If nothing matched confidently, try pattern similarity
        if best[0] is None or best[1] < 0.4:
            # check sample patterns from each intent
            for intent_name, intent_data in self.intents.items():
                patterns = intent_data.get('patterns', [])
                for pat in patterns:
                    sim = sequence_similarity(message.lower(), pat.lower())
                    if sim > best[1]:
                        best = (intent_name, sim)

        return best

    def should_start_mock(self, message):
        """Check if message contains mock interview keywords."""
        mock_keywords = ['mock', 'interview', 'practice', 'simulation', 'begin', 'start']
        msg_lower = message.lower()
        # check if 'mock' or 'interview' or 'practice' appears with context
        if any(k in msg_lower for k in mock_keywords):
            # filter out false positives like 'practice resume'
            if 'mock' in msg_lower or ('interview' in msg_lower and 'practice' in msg_lower):
                return True
        return False

    def get_reply(self, message):
        """Return a reply string for a message."""
        # Check for mock interview trigger first
        if self.should_start_mock(message):
            return "__MOCK_START__"  # special signal to frontend

        intent, score = self.match_intent(message)
        if intent and score >= 0.35:
            replies = self.intents[intent].get('responses', [])
            # choose first response for determinism (can randomize)
            if replies:
                return replies[0]

        # Fallback
        return (
            "I can help with placement prep: resume, interviews, aptitude. "
            "Try: 'resume tips' or type 'start mock interview' to begin!"
        )
