import json
import os
from difflib import get_close_matches
from typing import Tuple

HERE = os.path.dirname(__file__)
KB_PATH = os.path.join(HERE, "data", "kb.json")


class SimpleKB:
    """
    Tiny knowledge-base retriever using simple fuzzy matching.
    Placeholder for RAG (retrieval) — in production replace with vector DB + semantic search.
    """
    def __init__(self):
        try:
            with open(KB_PATH, 'r', encoding='utf-8') as f:
                self.kb = json.load(f)
        except FileNotFoundError:
            self.kb = []
        self.questions = [item.get('question', '') for item in self.kb]

    def answer(self, question: str) -> Tuple[str, float, str]:
        # exact match
        for item in self.kb:
            if question.lower() == item.get('question', '').lower():
                return item.get('answer', ''), 1.0, item.get('id', 'kb')
        # fuzzy match
        matches = get_close_matches(question, self.questions, n=1, cutoff=0.5)
        if matches:
            matched = matches[0]
            idx = self.questions.index(matched)
            item = self.kb[idx]
            return item.get('answer', ''), 0.8, item.get('id', 'kb')
        # fallback
        return "Извините, я не нашёл ответ. Попробуйте уточнить запрос.", 0.0, 'none'

