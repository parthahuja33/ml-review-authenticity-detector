"""
Training script for the fake review detection model.

This script trains a machine learning model to detect fake reviews
using the deceptive-opinion dataset. It compares multiple models
and saves the best performing one.

Usage:
    python scripts/train_model.py
    
    Or from project root:
    python -m scripts.train_model
"""
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.ml.pipeline import MLPipeline


def main():
    """Main training function."""
    print("=" * 70)
    print(" " * 15 + "🔍 FAKE REVIEW DETECTION")
    print(" " * 20 + "MODEL TRAINING")
    print("=" * 70)
    
    # Initialize pipeline
    pipeline = MLPipeline(data_path="data/deceptive-opinion.csv")
    
    # Run complete pipeline
    results = pipeline.run_full_pipeline(
        model_types=['naive_bayes', 'svm', 'logistic'],
        vectorizer_type='count',
        test_size=0.3
    )
    
    # Print summary
    print("\n" + "=" * 70)
    print("📊 TRAINING SUMMARY")
    print("=" * 70)
    print(f"Best Model: {results['best_model_name'].upper()}")
    print(f"Test Accuracy: {results['metrics'][results['best_model_name']]['test_accuracy']:.4f}")
    print(f"F1 Score: {results['metrics'][results['best_model_name']]['f1_score']:.4f}")
    print(f"Precision: {results['metrics'][results['best_model_name']]['precision']:.4f}")
    print(f"Recall: {results['metrics'][results['best_model_name']]['recall']:.4f}")
    
    print("\n" + "=" * 70)
    print("✅ TRAINING COMPLETE!")
    print("=" * 70)
    print("\n💡 Next Steps:")
    print("   1. Start the FastAPI server:")
    print("      uvicorn app.main:app --reload")
    print("\n   2. Test the API at:")
    print("      http://localhost:8000/docs")
    print("\n   3. Try a prediction:")
    print("      POST /api/v1/reviews with your review text")
    print("\n" + "=" * 70)


if __name__ == "__main__":
    main()
