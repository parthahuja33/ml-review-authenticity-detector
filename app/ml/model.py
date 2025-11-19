"""ML model for fake review detection."""
import pickle
from typing import Tuple, Dict
from pathlib import Path
from functools import lru_cache
from textblob import TextBlob
from app.core.config import settings


class FakeReviewDetector:
    """Fake review detection model wrapper."""
    
    def __init__(self):
        self.model = None
        self.vectorizer = None
        self._load_model()
    
    def _load_model(self):
        """Load pre-trained model and vectorizer."""
        try:
            model_path = Path(settings.MODEL_PATH)
            vec_path = Path(settings.VECTORIZER_PATH)
            
            if model_path.exists() and vec_path.exists():
                with open(model_path, 'rb') as f:
                    self.model = pickle.load(f)
                with open(vec_path, 'rb') as f:
                    self.vectorizer = pickle.load(f)
                print("✓ Model loaded")
            else:
                print("⚠ Model not found. Train with: python scripts/train_model.py")
        except Exception as e:
            print(f"✗ Model load error: {e}")
    
    def predict(self, text: str) -> Tuple[str, float]:
        """Predict if review is fake or genuine."""
        if not self.model or not self.vectorizer:
            raise ValueError("Model not loaded")
        
        vec = self.vectorizer.transform([text]).toarray()
        pred = self.model.predict(vec)[0]
        
        conf = (float(max(self.model.predict_proba(vec)[0])) 
                if hasattr(self.model, 'predict_proba') else 0.85)
        
        return ("Genuine" if pred == 1 else "Fake", conf)
    
    @lru_cache(maxsize=1000)
    def _analyze_sentiment(self, text: str) -> Tuple[float, float]:
        """Cached sentiment analysis."""
        polarity = TextBlob(text).sentiment.polarity
        return polarity, round(abs(polarity) * 10, 2)
    
    def predict_with_sentiment(self, text: str) -> Dict[str, float]:
        """Predict and analyze sentiment."""
        prediction, confidence = self.predict(text)
        polarity, rating = self._analyze_sentiment(text)
        
        return {
            "prediction": prediction,
            "confidence": confidence,
            "sentiment_polarity": polarity,
            "rating": rating
        }


detector = FakeReviewDetector()

def get_detector() -> FakeReviewDetector:
    return detector

