@echo off
REM ===================================
REM Startup Script for Windows
REM ===================================

echo.
echo ============================================
echo    Fake Review Detection API
echo    Startup Script for Windows
echo ============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist "venv\" (
    echo [INFO] Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo [INFO] Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo [INFO] Installing dependencies...
pip install -r requirements.txt --quiet

REM Download NLTK data
echo [INFO] Downloading NLTK data...
python -c "import nltk; nltk.download('brown', quiet=True); nltk.download('punkt', quiet=True)"

REM Check if model exists
if not exist "model\model.pkl" (
    echo.
    echo [WARNING] ML model not found!
    set /p train="Train model now? (y/n): "
    if /i "%train%"=="y" (
        echo [INFO] Training model...
        python scripts\train_model.py
    )
)

REM Start server
echo.
echo ============================================
echo    Starting FastAPI Server...
echo ============================================
echo.
python start.py %*

pause

