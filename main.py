from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List
from sentiment_model import get_analyzer
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Sentiment Analysis API",
    description="Analyze sentiment of text using DistilBERT",
    version="2.0"
)

# Load model on startup
@app.on_event("startup")
async def startup_event():
    logger.info("Starting up...")
    get_analyzer()  # This loads the model
    logger.info("Ready to serve requests!")

# Request/Response models
class TextInput(BaseModel):
    text: str = Field(..., min_length=1, max_length=512, description="Text to analyze")

class BatchTextInput(BaseModel):
    texts: List[str] = Field(..., min_items=1, max_items=10, description="List of texts to analyze")

class SentimentResponse(BaseModel):
    text: str
    sentiment: str
    confidence: float

class BatchSentimentResponse(BaseModel):
    results: List[SentimentResponse]

# Endpoints
@app.get("/")
def read_root():
    return {
        "message": "Sentiment Analysis API",
        "model": "DistilBERT",
        "version": "2.0",
        "endpoints": {
            "POST /analyze": "Analyze single text",
            "POST /analyze/batch": "Analyze multiple texts",
            "GET /health": "Health check"
        }
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "model": "loaded",
        "version": "2.0"
    }

@app.post("/analyze", response_model=SentimentResponse)
def analyze_sentiment(input: TextInput):
    """Analyze sentiment of a single text"""
    try:
        analyzer = get_analyzer()
        result = analyzer.analyze(input.text)
        return result
    except Exception as e:
        logger.error(f"Error analyzing sentiment: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/analyze/batch", response_model=BatchSentimentResponse)
def analyze_batch_sentiment(input: BatchTextInput):
    """Analyze sentiment of multiple texts"""
    try:
        analyzer = get_analyzer()
        results = analyzer.analyze_batch(input.texts)
        return {"results": results}
    except Exception as e:
        logger.error(f"Error analyzing batch sentiment: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# Example texts for testing
@app.get("/examples")
def get_examples():
    return {
        "positive": [
            "I love this product! It's amazing!",
            "Best purchase I've ever made.",
            "Absolutely fantastic experience!"
        ],
        "negative": [
            "This is terrible. Complete waste of money.",
            "Worst service ever. Very disappointed.",
            "I hate this so much."
        ],
        "neutral": [
            "The product arrived on time.",
            "It's okay, nothing special.",
            "Standard quality."
        ]
    }