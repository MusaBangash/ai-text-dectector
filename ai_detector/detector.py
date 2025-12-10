
import json
import re
from pathlib import Path

class AIDetector:
    def __init__(self, phrase_file: str = None):
        base_path = Path(__file__).resolve().parent

        # Default: ai_phrases.json inside ai_detector/
        self.phrase_file = phrase_file or str(base_path / "ai_phrases.json")

        # Load AI phrases
        with open(self.phrase_file, "r", encoding="utf-8") as f:
            data = json.load(f)
            self.ai_phrases = data.get("phrases", [])

    def detect_phrase_hits(self, text: str):
        text_lower = text.lower()
        hits = []

        for phrase in self.ai_phrases:
            pattern = r"\b" + re.escape(phrase.lower()) + r"\b"
            if re.search(pattern, text_lower):
                hits.append(phrase)

        return hits

    def calculate_confidence(self, hits: list, text: str) -> float:
        if not hits:
            return 0.0

        total_words = max(len(text.split()), 1)
        phrase_weight = len(hits) * 3
        confidence = (phrase_weight / total_words) * 100

        return min(confidence, 95.0)

    def analyze(self, text: str) -> dict:
        hits = self.detect_phrase_hits(text)
        confidence = self.calculate_confidence(hits, text)

        return {
            "ai_phrases_detected": hits,
            "confidence_score": round(confidence, 2),
            "is_likely_ai": confidence > 25
        }
