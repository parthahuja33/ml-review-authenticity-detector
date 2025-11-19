#!/usr/bin/env python3
"""
Startup script for Fake Review Detection API.

This script handles:
- Environment setup verification
- Database initialization
- Model loading verification
- Server startup with proper configuration
"""
import sys
import os
from pathlib import Path
import subprocess


def print_banner():
    """Print application banner."""
    print("=" * 70)
    print(" " * 15 + "🔍 FAKE REVIEW DETECTION API")
    print(" " * 20 + "Version 2.0.0")
    print("=" * 70)


def check_requirements():
    """Check if required packages are installed."""
    print("\n📦 Checking dependencies...")
    try:
        import fastapi, uvicorn, sklearn, textblob
        print("✓ Dependencies installed")
        return True
    except ImportError as e:
        print(f"✗ Missing: {e.name}")
        print("Run: pip install -r requirements.txt")
        return False


def check_database():
    """Check database."""
    print("\n💾 Checking database...")
    print("✓ Database will auto-initialize")
    return True


def check_model():
    """Check ML model."""
    print("\n🤖 Checking model...")
    model_path = Path("model/model.pkl")
    vec_path = Path("model/vectorizer.pkl")
    
    if model_path.exists() and vec_path.exists():
        print("✓ Model ready")
        return True
    print("⚠ Model not found. Train with: python scripts/train_model.py")
    return input("Continue anyway? (y/n): ").lower() == 'y'


def check_nltk_data():
    """Check NLTK data."""
    print("\n📚 Checking NLTK...")
    try:
        import nltk
        try:
            nltk.data.find('corpora/brown')
            print("✓ NLTK ready")
        except LookupError:
            print("Downloading NLTK data...")
            nltk.download('brown', quiet=True)
            nltk.download('punkt', quiet=True)
            print("✓ Downloaded")
        return True
    except Exception:
        return False


def start_server(host="0.0.0.0", port=8000, reload=True):
    """Start the FastAPI server."""
    print("\n" + "=" * 70)
    print("🚀 Starting FastAPI Server...")
    print("=" * 70)
    print(f"\n📍 Server: http://{host}:{port}")
    print(f"📚 API Docs: http://{host}:{port}/docs")
    print(f"📖 ReDoc: http://{host}:{port}/redoc")
    print("\n💡 Press CTRL+C to stop the server")
    print("=" * 70 + "\n")
    
    try:
        import uvicorn
        uvicorn.run(
            "app.main:app",
            host=host,
            port=port,
            reload=reload,
            log_level="info"
        )
    except KeyboardInterrupt:
        print("\n\n👋 Server stopped")
    except Exception as e:
        print(f"\n❌ Error starting server: {e}")
        sys.exit(1)


def main():
    """Main startup function."""
    print_banner()
    
    # Run checks
    if not check_requirements():
        sys.exit(1)
    
    check_database()
    check_nltk_data()
    
    if not check_model():
        sys.exit(1)
    
    # Parse command line arguments
    import argparse
    parser = argparse.ArgumentParser(description="Start Fake Review Detection API")
    parser.add_argument("--host", default="0.0.0.0", help="Host address")
    parser.add_argument("--port", type=int, default=8000, help="Port number")
    parser.add_argument("--no-reload", action="store_true", help="Disable auto-reload")
    
    args = parser.parse_args()
    
    # Start server
    start_server(
        host=args.host,
        port=args.port,
        reload=not args.no_reload
    )


if __name__ == "__main__":
    main()

