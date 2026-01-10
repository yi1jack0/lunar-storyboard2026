# Local development script for PowerShell
# Run this from the backend folder
# 
# IMPORTANT: Set these environment variables BEFORE running this script:
#   $env:GROK_API_KEY = "your-grok-api-key"
#   $env:GEMINI_API_KEY = "your-gemini-api-key"

Write-Host "============================================" -ForegroundColor Cyan
Write-Host " Character Generator API - Local Dev" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan

# Check if API keys are set
if (-not $env:GROK_API_KEY) {
    Write-Host "`nERROR: GROK_API_KEY not set!" -ForegroundColor Red
    Write-Host "Please set it with: `$env:GROK_API_KEY = 'your-key'" -ForegroundColor Yellow
    exit 1
}

if (-not $env:GEMINI_API_KEY) {
    Write-Host "`nERROR: GEMINI_API_KEY not set!" -ForegroundColor Red
    Write-Host "Please set it with: `$env:GEMINI_API_KEY = 'your-key'" -ForegroundColor Yellow
    exit 1
}

Write-Host "`nAPI Keys configured. Starting server..." -ForegroundColor Green
Write-Host ""

python app.py
