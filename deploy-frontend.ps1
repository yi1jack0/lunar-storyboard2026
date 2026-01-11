# ============================================
# Frontend Deployment Script - Firebase Hosting
# ============================================
# Run this script from the project root directory
# Usage: .\deploy-frontend.ps1

Write-Host "============================================" -ForegroundColor Cyan
Write-Host "  Lunar Storyboard - Frontend Deployment" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""

# ============================================
# STEP 1: CHECK FIREBASE CLI
# ============================================
Write-Host "[1/5] Checking Firebase CLI..." -ForegroundColor Yellow

$firebaseVersion = firebase --version 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Host "  ❌ Firebase CLI not found!" -ForegroundColor Red
    Write-Host "  Install with: npm install -g firebase-tools" -ForegroundColor Yellow
    Write-Host "  Then run: firebase login" -ForegroundColor Yellow
    exit 1
}
Write-Host "  ✅ Firebase CLI v$firebaseVersion" -ForegroundColor Green

# ============================================
# STEP 2: CHECK API_BASE URL IN FRONTEND
# ============================================
Write-Host ""
Write-Host "[2/5] Checking frontend configuration..." -ForegroundColor Yellow

$configPath = "$PSScriptRoot\frontend\js\config.js"
$configContent = Get-Content -Path $configPath -Raw

# Extract current API_BASE
if ($configContent -match "const API_BASE = '([^']+)'") {
    $currentApiBase = $matches[1]
    Write-Host "  Current API_BASE: $currentApiBase" -ForegroundColor Cyan

    if ($currentApiBase -like "*localhost*") {
        Write-Host ""
        Write-Host "  ⚠️  WARNING: API_BASE is set to localhost!" -ForegroundColor Yellow
        Write-Host "  You should update it to your Cloud Run URL before deploying." -ForegroundColor Yellow
        Write-Host ""
        $continue = Read-Host "  Continue anyway? (y/N)"
        if ($continue -ne "y" -and $continue -ne "Y") {
            Write-Host ""
            Write-Host "  Edit the API_BASE in:" -ForegroundColor White
            Write-Host "  $configPath" -ForegroundColor Gray
            Write-Host ""
            Write-Host "  Find this line:" -ForegroundColor White
            Write-Host "  const API_BASE = 'https://your-backend-url.run.app'" -ForegroundColor Gray
            exit 1
        }
    } else {
        Write-Host "  ✅ API_BASE looks good (not localhost)" -ForegroundColor Green
    }
} else {
    Write-Host "  ⚠️  Could not find API_BASE in config.js" -ForegroundColor Yellow
}

# ============================================
# STEP 3: CONFIGURE GOOGLE CLIENT ID
# ============================================
Write-Host ""
Write-Host "[3/5] Configuring Google Client ID..." -ForegroundColor Yellow

$googleClientId = $env:GOOGLE_CLIENT_ID
if ([string]::IsNullOrEmpty($googleClientId)) {
    Write-Host "  ❌ GOOGLE_CLIENT_ID environment variable not set!" -ForegroundColor Red
    Write-Host "  Set it with: \$env:GOOGLE_CLIENT_ID = 'your-client-id'" -ForegroundColor Yellow
    Write-Host "  Or add it to your environment variables" -ForegroundColor Yellow
    exit 1
}

Write-Host "  ✅ GOOGLE_CLIENT_ID found" -ForegroundColor Green

# Replace placeholder in index.html
$htmlPath = "$PSScriptRoot\frontend\index.html"
$htmlContent = Get-Content -Path $htmlPath -Raw
$htmlContent = $htmlContent -replace '__GOOGLE_CLIENT_ID__', $googleClientId
Set-Content -Path $htmlPath -Value $htmlContent
Write-Host "  ✅ Google Client ID configured in index.html" -ForegroundColor Green

# ============================================
# STEP 4: CHECK FIREBASE PROJECT
# ============================================
Write-Host ""
Write-Host "[4/5] Checking Firebase project..." -ForegroundColor Yellow

Set-Location -Path $PSScriptRoot

# Check if firebase.json exists
if (-not (Test-Path "firebase.json")) {
    Write-Host "  ❌ firebase.json not found!" -ForegroundColor Red
    Write-Host "  Run: firebase init hosting" -ForegroundColor Yellow
    exit 1
}
Write-Host "  ✅ firebase.json found" -ForegroundColor Green

# Get current project
$firebaseProject = firebase use 2>&1 | Select-String "Active Project:" | ForEach-Object { $_ -replace "Active Project: ", "" }
if ([string]::IsNullOrEmpty($firebaseProject)) {
    $firebaseProject = firebase use 2>&1 | Select-Object -First 1
}
Write-Host "  ✅ Project: $firebaseProject" -ForegroundColor Green

# ============================================
# STEP 5: DEPLOY TO FIREBASE HOSTING
# ============================================
Write-Host ""
Write-Host "[5/5] Deploying to Firebase Hosting..." -ForegroundColor Yellow
Write-Host ""

firebase deploy --only hosting

if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "  ❌ Deployment failed!" -ForegroundColor Red
    exit 1
}

# ============================================
# SUCCESS
# ============================================
Write-Host ""
Write-Host "============================================" -ForegroundColor Green
Write-Host "  ✅ FRONTEND DEPLOYMENT SUCCESSFUL!" -ForegroundColor Green
Write-Host "============================================" -ForegroundColor Green
Write-Host ""

# Try to get hosting URL
$hostingUrl = "https://$firebaseProject.web.app"
Write-Host "Frontend URL: $hostingUrl" -ForegroundColor Cyan
Write-Host ""

Write-Host "Opening in browser..." -ForegroundColor Yellow
Start-Process $hostingUrl

Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "  Deployment Complete!" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
