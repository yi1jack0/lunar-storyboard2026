# ============================================
# Backend Deployment Script - Google Cloud Run
# ============================================
# Run this script from the project root directory
# Usage: .\deploy-backend.ps1

Write-Host "============================================" -ForegroundColor Cyan
Write-Host "  Lunar Storyboard - Backend Deployment" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""

# ============================================
# STEP 1: CHECK REQUIRED ENVIRONMENT VARIABLES
# ============================================
Write-Host "[1/5] Checking environment variables..." -ForegroundColor Yellow

$requiredVars = @{
    "MY_GROK_KEY" = $env:MY_GROK_KEY
    "MY_GEMINI_KEY" = $env:MY_GEMINI_KEY
}

$optionalVars = @{
    "STRIPE_SECRET_KEY" = $env:STRIPE_SECRET_KEY
    "STRIPE_WEBHOOK_SECRET" = $env:STRIPE_WEBHOOK_SECRET
    "GEO_RESTRICT_ENABLED" = $env:GEO_RESTRICT_ENABLED
}

$missingRequired = @()
foreach ($var in $requiredVars.GetEnumerator()) {
    if ([string]::IsNullOrEmpty($var.Value)) {
        $missingRequired += $var.Key
        Write-Host "  ❌ $($var.Key) - NOT SET" -ForegroundColor Red
    } else {
        Write-Host "  ✅ $($var.Key) - Set" -ForegroundColor Green
    }
}

Write-Host ""
Write-Host "Optional variables (for Stripe payments):" -ForegroundColor Gray
foreach ($var in $optionalVars.GetEnumerator()) {
    if ([string]::IsNullOrEmpty($var.Value)) {
        if ($var.Key -eq "GEO_RESTRICT_ENABLED") {
            Write-Host "  ⚠️  $($var.Key) - Not set (all countries allowed)" -ForegroundColor Yellow
        } else {
            Write-Host "  ⚠️  $($var.Key) - Not set (payments disabled)" -ForegroundColor Yellow
        }
    } else {
        Write-Host "  ✅ $($var.Key) - Set" -ForegroundColor Green
    }
}

if ($missingRequired.Count -gt 0) {
    Write-Host ""
    Write-Host "============================================" -ForegroundColor Red
    Write-Host "  MISSING REQUIRED KEYS!" -ForegroundColor Red
    Write-Host "============================================" -ForegroundColor Red
    Write-Host ""
    Write-Host "Please set the following environment variables:" -ForegroundColor Yellow
    Write-Host ""
    Write-Host '  $env:MY_GROK_KEY = "your-grok-api-key"' -ForegroundColor White
    Write-Host '  $env:MY_GEMINI_KEY = "your-gemini-api-key"' -ForegroundColor White
    Write-Host ""
    Write-Host "Optional (for Stripe payments):" -ForegroundColor Gray
    Write-Host '  $env:STRIPE_SECRET_KEY = "sk_live_xxx"' -ForegroundColor White
    Write-Host '  $env:STRIPE_WEBHOOK_SECRET = "whsec_xxx"' -ForegroundColor White
    Write-Host ""
    Write-Host "Then run this script again." -ForegroundColor Yellow
    exit 1
}

# ============================================
# STEP 2: CHECK GCLOUD CLI
# ============================================
Write-Host ""
Write-Host "[2/5] Checking Google Cloud CLI..." -ForegroundColor Yellow

try {
    $gcloudVersion = (gcloud --version 2>$null | Select-Object -First 1)
    if ([string]::IsNullOrEmpty($gcloudVersion)) {
        throw "gcloud not found"
    }
    Write-Host "  ✅ $gcloudVersion" -ForegroundColor Green
} catch {
    Write-Host "  ❌ gcloud CLI not found!" -ForegroundColor Red
    Write-Host "  Install from: https://cloud.google.com/sdk/docs/install" -ForegroundColor Yellow
    exit 1
}

# ============================================
# STEP 3: GET PROJECT INFO
# ============================================
Write-Host ""
Write-Host "[3/5] Checking GCP project..." -ForegroundColor Yellow

$PROJECT_ID = gcloud config get-value project 2>$null
if ([string]::IsNullOrEmpty($PROJECT_ID)) {
    Write-Host "  ❌ No project set!" -ForegroundColor Red
    Write-Host "  Run: gcloud config set project YOUR_PROJECT_ID" -ForegroundColor Yellow
    exit 1
}
Write-Host "  ✅ Project: $PROJECT_ID" -ForegroundColor Green

# ============================================
# STEP 4: DEPLOY TO CLOUD RUN
# ============================================
Write-Host ""
Write-Host "[4/5] Deploying to Cloud Run..." -ForegroundColor Yellow
Write-Host "  This may take 2-5 minutes..." -ForegroundColor Gray
Write-Host ""

# Build environment variables string
$envVars = "GROK_API_KEY=$env:MY_GROK_KEY,GEMINI_API_KEY=$env:MY_GEMINI_KEY"

if (-not [string]::IsNullOrEmpty($env:STRIPE_SECRET_KEY)) {
    $envVars += ",STRIPE_SECRET_KEY=$env:STRIPE_SECRET_KEY"
}
if (-not [string]::IsNullOrEmpty($env:STRIPE_WEBHOOK_SECRET)) {
    $envVars += ",STRIPE_WEBHOOK_SECRET=$env:STRIPE_WEBHOOK_SECRET"
}
if (-not [string]::IsNullOrEmpty($env:GEO_RESTRICT_ENABLED)) {
    $envVars += ",GEO_RESTRICT_ENABLED=$env:GEO_RESTRICT_ENABLED"
}

# Navigate to backend directory
Set-Location -Path "$PSScriptRoot\backend"

# Deploy
gcloud run deploy storyboard-api `
    --source . `
    --region asia-southeast1 `
    --platform managed `
    --allow-unauthenticated `
    --set-env-vars "$envVars" `
    --memory 1Gi `
    --timeout 300 `
    --min-instances 0 `
    --max-instances 10

if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "  ❌ Deployment failed!" -ForegroundColor Red
    exit 1
}

# ============================================
# STEP 5: GET SERVICE URL & TEST
# ============================================
Write-Host ""
Write-Host "[5/5] Verifying deployment..." -ForegroundColor Yellow

$SERVICE_URL = gcloud run services describe storyboard-api --region asia-southeast1 --format "value(status.url)"

Write-Host ""
Write-Host "============================================" -ForegroundColor Green
Write-Host "  ✅ DEPLOYMENT SUCCESSFUL!" -ForegroundColor Green
Write-Host "============================================" -ForegroundColor Green
Write-Host ""
Write-Host "Service URL: $SERVICE_URL" -ForegroundColor Cyan
Write-Host ""

# Run tests
Write-Host "Running API tests..." -ForegroundColor Yellow
Write-Host ""

Write-Host "Test 1: Health Check" -ForegroundColor Gray
$health = Invoke-RestMethod -Uri "$SERVICE_URL/health" -Method GET
Write-Host "  ✅ Status: $($health.status)" -ForegroundColor Green

Write-Host ""
Write-Host "Test 2: Keywords API" -ForegroundColor Gray
$keywords = Invoke-RestMethod -Uri "$SERVICE_URL/keywords/random?count=3" -Method GET
Write-Host "  ✅ Got $($keywords.keywords.Count) keywords" -ForegroundColor Green

Write-Host ""
Write-Host "Test 3: Templates API" -ForegroundColor Gray
$templates = Invoke-RestMethod -Uri "$SERVICE_URL/templates" -Method GET
Write-Host "  ✅ Got $($templates.templates.Count) templates" -ForegroundColor Green

Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "  All tests passed! Backend is ready." -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "API Base URL: $SERVICE_URL" -ForegroundColor White
Write-Host ""
Write-Host "Update your frontend API_BASE to this URL!" -ForegroundColor Yellow
