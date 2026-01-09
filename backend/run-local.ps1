# Local development script for PowerShell
# Run this from the backend folder

Write-Host "============================================" -ForegroundColor Cyan
Write-Host " Character Generator API - Local Dev" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan

# Check if API keys are set
if (-not $env:GROK_API_KEY) {
    Write-Host "`nERROR: GROK_API_KEY not set!" -ForegroundColor Red
    Write-Host "`nRun these commands first:" -ForegroundColor Yellow
    Write-Host '  $env:GROK_API_KEY = "your-key-here"'
    Write-Host '  $env:GEMINI_API_KEY = "your-key-here"'
    Write-Host ""
    exit 1
}

if (-not $env:GEMINI_API_KEY) {
    Write-Host "`nERROR: GEMINI_API_KEY not set!" -ForegroundColor Red
    Write-Host "`nRun these commands first:" -ForegroundColor Yellow
    Write-Host '  $env:GROK_API_KEY = "your-key-here"'
    Write-Host '  $env:GEMINI_API_KEY = "your-key-here"'
    Write-Host ""
    exit 1
}

Write-Host "`nAPI Keys configured. Starting server..." -ForegroundColor Green
Write-Host ""

python app.py
