

import json
import os
from datetime import datetime

# Load AI meta-phrases from JSON file

def load_phrases(phrase_file="ai_phrases.json"):
    path = os.path.join(os.path.dirname(__file__), phrase_file)
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return [p.lower() for p in data["phrases"]]


class AIDetector:
    def __init__(self, phrase_file="ai_phrases.json"):
        self.phrases = load_phrases(phrase_file)

    def detect(self, text):
        text_lower = text.lower()

        for phrase in self.phrases:
            if phrase in text_lower:
                return {
                    "detected": True,
                    "phrase": phrase,
                    "message": f"AI-generated meta-text detected: '{phrase}'"
                }

        return {
            "detected": False,
            "phrase": None,
            "message": "No AI meta-text detected."
        }


# Optional: Simple logging system

def log_detection(text, phrase, log_file="detections_log.json"):
    entry = {
        "timestamp": datetime.now().isoformat(),
        "phrase": phrase,
        "sample": text[:200] + "..." if len(text) > 200 else text
    }

    if not os.path.exists(log_file):
        with open(log_file, "w", encoding="utf-8") as f:
            json.dump([], f, indent=4)

    with open(log_file, "r+", encoding="utf-8") as f:
        data = json.load(f)
        data.append(entry)
        f.seek(0)
        json.dump(data, f, indent=4)


# Example usage for testing
if __name__ == "__main__":
    detector = AIDetector()
    sample_text = "If you want I can create a more polished version."
    result = detector.detect(sample_text)
    print(result)

    if result["detected"]:
        log_detection(sample_text, result["phrase"])


# scripts/test_detector.py

import sys
from pathlib import Path

# Add project root to Python path
ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT))

from ai_detector.detector import AIDetector


def main():
    sample_text = """
    This text evaluates various factors and provides a structured analysis.
    It aims to deliver clarity and coherence.
    """

    detector = AIDetector()
    result = detector.analyze(sample_text)

    print("Detected Phrases:", result["ai_phrases_detected"])
    print("Confidence Score:", result["confidence_score"], "%")
    print("Likely AI:", result["is_likely_ai"])


if __name__ == "__main__":
    main()
