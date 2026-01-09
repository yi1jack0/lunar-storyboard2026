@echo off
REM Local development script for Windows
REM Run this from the backend folder

echo ============================================
echo  Character Generator API - Local Dev
echo ============================================

REM Check if API keys are set
if "%GROK_API_KEY%"=="" (
    echo.
    echo ERROR: GROK_API_KEY not set!
    echo.
    echo Run these commands first:
    echo   set GROK_API_KEY=your-key-here
    echo   set GEMINI_API_KEY=your-key-here
    echo.
    pause
    exit /b 1
)

if "%GEMINI_API_KEY%"=="" (
    echo.
    echo ERROR: GEMINI_API_KEY not set!
    echo.
    echo Run these commands first:
    echo   set GROK_API_KEY=your-key-here
    echo   set GEMINI_API_KEY=your-key-here
    echo.
    pause
    exit /b 1
)

echo.
echo API Keys configured. Starting server...
echo.

python app.py
