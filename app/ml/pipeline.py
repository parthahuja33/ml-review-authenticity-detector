"""
ML Pipeline for fake review detection model training and evaluation.

This module provides a comprehensive pipeline for:
- Data loading and preprocessing
- Feature extraction
- Model training (Naive Bayes and SVM)
- Model evaluation and comparison
- Model persistence
"""
import pickle
from pathlib import Path
from typing import Tuple, Dict, Any, Optional
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import (
    classification_report, 
    confusion_matrix, 
    accuracy_score,
    precision_recall_fscore_support
)


class MLPipeline:
    """Complete ML pipeline for fake review detection."""
    
    def __init__(self, data_path: str = "data/deceptive-opinion.csv"):
        """
        Initialize the ML pipeline.
        
        Args:
            data_path: Path to the training dataset
        """
        self.data_path = data_path
        self.vectorizer = None
        self.model = None
        self.X_train = None
        self.X_test = None
        self.y_train = None
        self.y_test = None
        
    def load_data(self) -> Tuple[pd.Series, np.ndarray]:
        """
        Load and preprocess the training data.
        
        Returns:
            Tuple of (features, labels)
        """
        print("📊 Loading dataset...")
        df = pd.read_csv(self.data_path)
        
        # Extract text and labels
        df_clean = df[['deceptive', 'text']].copy()
        
        # Encode labels: 0 for fake (deceptive), 1 for genuine (truthful)
        df_clean['deceptive'] = df_clean['deceptive'].map({
            'deceptive': 0,
            'truthful': 1
        })
        
        X = df_clean['text']
        y = df_clean['deceptive'].astype(int).values
        
        print(f"✓ Loaded {len(X)} samples")
        print(f"  - Fake reviews: {sum(y == 0)} ({sum(y == 0) / len(y) * 100:.1f}%)")
        print(f"  - Genuine reviews: {sum(y == 1)} ({sum(y == 1) / len(y) * 100:.1f}%)")
        
        return X, y
    
    def split_data(self, X: pd.Series, y: np.ndarray, 
                   test_size: float = 0.3, random_state: int = 42) -> None:
        """
        Split data into training and testing sets.
        
        Args:
            X: Feature data
            y: Labels
            test_size: Proportion of data for testing
            random_state: Random seed for reproducibility
        """
        print(f"\n📊 Splitting data ({int((1-test_size)*100)}% train, {int(test_size*100)}% test)...")
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            X, y, test_size=test_size, random_state=random_state, stratify=y
        )
        print(f"✓ Training samples: {len(self.X_train)}")
        print(f"✓ Testing samples: {len(self.X_test)}")
    
    def create_vectorizer(self, vectorizer_type: str = "count", 
                         max_features: int = 5000) -> CountVectorizer:
        """
        Create and fit a text vectorizer.
        
        Args:
            vectorizer_type: Type of vectorizer ("count" or "tfidf")
            max_features: Maximum number of features to extract
            
        Returns:
            Fitted vectorizer
        """
        print(f"\n🔤 Creating {vectorizer_type.upper()} vectorizer...")
        
        if vectorizer_type == "tfidf":
            self.vectorizer = TfidfVectorizer(
                max_features=max_features,
                ngram_range=(1, 2),
                min_df=2,
                max_df=0.95
            )
        else:
            self.vectorizer = CountVectorizer(
                max_features=max_features,
                ngram_range=(1, 2),
                min_df=2
            )
        
        # Fit on training data
        self.vectorizer.fit(self.X_train)
        print(f"✓ Vectorizer created with {len(self.vectorizer.get_feature_names_out())} features")
        
        return self.vectorizer
    
    def train_model(self, model_type: str = "svm") -> Tuple[Any, Dict[str, float]]:
        """
        Train a classification model.
        
        Args:
            model_type: Type of model ("naive_bayes", "svm", "logistic", or "random_forest")
            
        Returns:
            Tuple of (trained model, metrics dictionary)
        """
        print(f"\n🤖 Training {model_type.upper()} model...")
        
        # Transform data
        X_train_vec = self.vectorizer.transform(self.X_train)
        X_test_vec = self.vectorizer.transform(self.X_test)
        
        # Select model
        if model_type == "naive_bayes":
            model = MultinomialNB(alpha=0.1)
        elif model_type == "svm":
            model = SVC(kernel='linear', C=1.0, probability=True, random_state=42)
        elif model_type == "logistic":
            model = LogisticRegression(max_iter=1000, random_state=42)
        elif model_type == "random_forest":
            model = RandomForestClassifier(n_estimators=100, random_state=42)
        else:
            raise ValueError(f"Unknown model type: {model_type}")
        
        # Train model
        model.fit(X_train_vec, self.y_train)
        
        # Evaluate
        train_score = model.score(X_train_vec, self.y_train)
        test_score = model.score(X_test_vec, self.y_test)
        
        # Get predictions
        y_pred = model.predict(X_test_vec)
        
        # Calculate detailed metrics
        precision, recall, f1, _ = precision_recall_fscore_support(
            self.y_test, y_pred, average='weighted'
        )
        
        # Cross-validation score
        cv_scores = cross_val_score(model, X_train_vec, self.y_train, cv=5)
        
        metrics = {
            'model_type': model_type,
            'train_accuracy': train_score,
            'test_accuracy': test_score,
            'cv_accuracy_mean': cv_scores.mean(),
            'cv_accuracy_std': cv_scores.std(),
            'precision': precision,
            'recall': recall,
            'f1_score': f1
        }
        
        print(f"✓ {model_type.upper()} trained")
        print(f"  - Training accuracy: {train_score:.4f}")
        print(f"  - Testing accuracy: {test_score:.4f}")
        print(f"  - Cross-validation: {cv_scores.mean():.4f} (±{cv_scores.std():.4f})")
        print(f"  - F1 Score: {f1:.4f}")
        
        # Print classification report
        print(f"\n📈 Classification Report:")
        print(classification_report(self.y_test, y_pred, target_names=['Fake', 'Genuine']))
        
        # Print confusion matrix
        cm = confusion_matrix(self.y_test, y_pred)
        print(f"\n📊 Confusion Matrix:")
        print(f"                Predicted")
        print(f"              Fake  Genuine")
        print(f"Actual Fake   {cm[0][0]:4d}   {cm[0][1]:4d}")
        print(f"       Genuine {cm[1][0]:4d}   {cm[1][1]:4d}")
        
        return model, metrics
    
    def compare_models(self, model_types: list = None) -> Tuple[Any, str, Dict[str, Any]]:
        """
        Train and compare multiple models.
        
        Args:
            model_types: List of model types to compare
            
        Returns:
            Tuple of (best model, best model name, all metrics)
        """
        if model_types is None:
            model_types = ['naive_bayes', 'svm', 'logistic']
        
        print("\n" + "=" * 60)
        print("🏆 MODEL COMPARISON")
        print("=" * 60)
        
        models = {}
        all_metrics = {}
        
        for model_type in model_types:
            model, metrics = self.train_model(model_type)
            models[model_type] = model
            all_metrics[model_type] = metrics
        
        # Find best model based on test accuracy
        best_model_type = max(all_metrics.keys(), 
                            key=lambda k: all_metrics[k]['test_accuracy'])
        best_model = models[best_model_type]
        
        # Print comparison
        print("\n" + "=" * 60)
        print("📊 RESULTS SUMMARY")
        print("=" * 60)
        for model_type, metrics in all_metrics.items():
            marker = "✅" if model_type == best_model_type else "  "
            print(f"{marker} {model_type.upper():15s} - "
                  f"Train: {metrics['train_accuracy']:.4f} | "
                  f"Test: {metrics['test_accuracy']:.4f} | "
                  f"F1: {metrics['f1_score']:.4f}")
        
        print(f"\n🏆 Best model: {best_model_type.upper()}")
        
        self.model = best_model
        return best_model, best_model_type, all_metrics
    
    def save_model(self, model_path: str = "model/model.pkl", 
                   vectorizer_path: str = "model/vectorizer.pkl") -> None:
        """
        Save the trained model and vectorizer.
        
        Args:
            model_path: Path to save the model
            vectorizer_path: Path to save the vectorizer
        """
        print("\n💾 Saving model and vectorizer...")
        
        # Create directories if they don't exist
        Path(model_path).parent.mkdir(parents=True, exist_ok=True)
        Path(vectorizer_path).parent.mkdir(parents=True, exist_ok=True)
        
        # Save model
        with open(model_path, 'wb') as f:
            pickle.dump(self.model, f)
        
        # Save vectorizer
        with open(vectorizer_path, 'wb') as f:
            pickle.dump(self.vectorizer, f)
        
        # Get file sizes
        model_size = Path(model_path).stat().st_size / 1024
        vec_size = Path(vectorizer_path).stat().st_size / 1024
        
        print(f"✓ Model saved to: {model_path} ({model_size:.1f} KB)")
        print(f"✓ Vectorizer saved to: {vectorizer_path} ({vec_size:.1f} KB)")
    
    @staticmethod
    def load_model(model_path: str = "model/model.pkl",
                   vectorizer_path: str = "model/vectorizer.pkl") -> Tuple[Any, Any]:
        """
        Load a saved model and vectorizer.
        
        Args:
            model_path: Path to the saved model
            vectorizer_path: Path to the saved vectorizer
            
        Returns:
            Tuple of (model, vectorizer)
        """
        with open(model_path, 'rb') as f:
            model = pickle.load(f)
        
        with open(vectorizer_path, 'rb') as f:
            vectorizer = pickle.load(f)
        
        return model, vectorizer
    
    def run_full_pipeline(self, model_types: list = None,
                         vectorizer_type: str = "count",
                         test_size: float = 0.3) -> Dict[str, Any]:
        """
        Run the complete ML pipeline.
        
        Args:
            model_types: List of model types to compare
            vectorizer_type: Type of vectorizer to use
            test_size: Proportion of data for testing
            
        Returns:
            Dictionary with pipeline results
        """
        print("=" * 60)
        print("🚀 FAKE REVIEW DETECTION - ML PIPELINE")
        print("=" * 60)
        
        # Load data
        X, y = self.load_data()
        
        # Split data
        self.split_data(X, y, test_size=test_size)
        
        # Create vectorizer
        self.create_vectorizer(vectorizer_type=vectorizer_type)
        
        # Train and compare models
        best_model, best_model_name, all_metrics = self.compare_models(model_types)
        
        # Save best model
        self.save_model()
        
        print("\n" + "=" * 60)
        print("✅ PIPELINE COMPLETE!")
        print("=" * 60)
        
        return {
            'best_model': best_model,
            'best_model_name': best_model_name,
            'vectorizer': self.vectorizer,
            'metrics': all_metrics
        }


def quick_train(data_path: str = "data/deceptive-opinion.csv",
                model_types: list = None,
                vectorizer_type: str = "count") -> Dict[str, Any]:
    """
    Quick training function for convenience.
    
    Args:
        data_path: Path to training data
        model_types: List of model types to compare
        vectorizer_type: Type of vectorizer
        
    Returns:
        Pipeline results dictionary
    """
    pipeline = MLPipeline(data_path=data_path)
    return pipeline.run_full_pipeline(
        model_types=model_types,
        vectorizer_type=vectorizer_type
    )


if __name__ == "__main__":
    # Run the pipeline
    results = quick_train(
        model_types=['naive_bayes', 'svm', 'logistic']
    )
    
    print("\n💡 Next steps:")
    print("   1. The model is ready to use in the FastAPI application")
    print("   2. Run the application: uvicorn app.main:app --reload")
    print("   3. Test predictions via API endpoints")

