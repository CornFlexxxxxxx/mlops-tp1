from transformers import pipeline
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SentimentAnalyzer:
    def __init__(self):
        logger.info("Loading sentiment analysis model...")
        # Using a small, fast model
        self.classifier = pipeline(
            "sentiment-analysis",
            model="distilbert-base-uncased-finetuned-sst-2-english"
        )
        logger.info("Model loaded successfully!")
    
    def analyze(self, text: str):
        """Analyze sentiment of text"""
        result = self.classifier(text)[0]
        return {
            "text": text,
            "sentiment": result['label'],
            "confidence": round(result['score'], 4)
        }
    
    def analyze_batch(self, texts: list[str]):
        """Analyze sentiment of multiple texts"""
        results = self.classifier(texts)
        return [
            {
                "text": text,
                "sentiment": result['label'],
                "confidence": round(result['score'], 4)
            }
            for text, result in zip(texts, results)
        ]

# Global instance
_analyzer = None

def get_analyzer():
    global _analyzer
    if _analyzer is None:
        _analyzer = SentimentAnalyzer()
    return _analyzer