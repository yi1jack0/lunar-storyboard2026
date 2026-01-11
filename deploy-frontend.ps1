# ============================================
# Frontend Deployment Script - Firebase Hosting
# ============================================
# Run this script from the project root directory
# Usage: .\deploy-frontend.ps1
#
# Prerequisites:
# 1. Firebase CLI installed (npm install -g firebase-tools)
# 2. Firebase login completed (firebase login)
# 3. GOOGLE_CLIENT_ID environment variable set
# 4. API_BASE configured in frontend/js/config.js
#
# To set GOOGLE_CLIENT_ID temporarily:
#   $env:GOOGLE_CLIENT_ID = "your-google-client-id.apps.googleusercontent.com"
#
# To set permanently (Windows):
#   [System.Environment]::SetEnvironmentVariable('GOOGLE_CLIENT_ID', 'your-id', 'User')
# ============================================

Write-Host "============================================" -ForegroundColor Cyan
Write-Host "  Lunar Storyboard - Frontend Deployment" -ForegroundColor Cyan
Write-Host "  Modular Component-Based Architecture" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""

# ============================================
# STEP 1: CHECK FIREBASE CLI
# ============================================
Write-Host "[1/6] Checking Firebase CLI..." -ForegroundColor Yellow

$firebaseVersion = firebase --version 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Host "  ❌ Firebase CLI not found!" -ForegroundColor Red
    Write-Host "  Install with: npm install -g firebase-tools" -ForegroundColor Yellow
    Write-Host "  Then run: firebase login" -ForegroundColor Yellow
    exit 1
}
Write-Host "  ✅ Firebase CLI v$firebaseVersion" -ForegroundColor Green

# ============================================
# STEP 2: VERIFY MODULAR STRUCTURE
# ============================================
Write-Host ""
Write-Host "[2/6] Verifying modular frontend structure..." -ForegroundColor Yellow

$requiredFiles = @(
    "frontend\index.html",
    "frontend\js\config.js",
    "frontend\js\auth.js",
    "frontend\js\ui.js",
    "frontend\js\credits.js",
    "frontend\js\main.js",
    "frontend\components\header.html",
    "frontend\components\main-layout.html",
    "frontend\components\modals.html",
    "frontend\components\login-overlay.html",
    "frontend\css\variables.css",
    "frontend\css\base.css"
)

$missingFiles = @()
foreach ($file in $requiredFiles) {
    $fullPath = Join-Path $PSScriptRoot $file
    if (-not (Test-Path $fullPath)) {
        $missingFiles += $file
    }
}

if ($missingFiles.Count -gt 0) {
    Write-Host "  ❌ Missing required files:" -ForegroundColor Red
    foreach ($file in $missingFiles) {
        Write-Host "    - $file" -ForegroundColor Red
    }
    exit 1
}

Write-Host "  ✅ All modular files present (${requiredFiles.Count} files)" -ForegroundColor Green

# ============================================
# STEP 3: CHECK API_BASE URL IN CONFIG.JS
# ============================================
Write-Host ""
Write-Host "[3/6] Checking API configuration..." -ForegroundColor Yellow

$configPath = "$PSScriptRoot\frontend\js\config.js"
$configContent = Get-Content -Path $configPath -Raw

# Extract current API_BASE
if ($configContent -match "const API_BASE = '([^']+)'") {
    $currentApiBase = $matches[1]
    Write-Host "  Current API_BASE: $currentApiBase" -ForegroundColor Cyan

    if ($currentApiBase -like "*localhost*") {
        Write-Host ""
        Write-Host "  ⚠️  WARNING: API_BASE is set to localhost!" -ForegroundColor Yellow
        Write-Host "  Production deployments require a Cloud Run URL." -ForegroundColor Yellow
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
        Write-Host "  ✅ API_BASE configured: ${currentApiBase}" -ForegroundColor Green
    }
} else {
    Write-Host "  ❌ Could not find API_BASE in config.js!" -ForegroundColor Red
    Write-Host "  Ensure config.js contains: const API_BASE = 'your-url'" -ForegroundColor Yellow
    exit 1
}

# ============================================
# STEP 4: CONFIGURE GOOGLE CLIENT ID
# ============================================
Write-Host ""
Write-Host "[4/6] Configuring Google Client ID..." -ForegroundColor Yellow

$googleClientId = $env:GOOGLE_CLIENT_ID
if ([string]::IsNullOrEmpty($googleClientId)) {
    Write-Host "  ❌ GOOGLE_CLIENT_ID environment variable not set!" -ForegroundColor Red
    Write-Host ""
    Write-Host "  To set temporarily (this session only):" -ForegroundColor Yellow
    Write-Host "    `$env:GOOGLE_CLIENT_ID = 'your-client-id.apps.googleusercontent.com'" -ForegroundColor Gray
    Write-Host ""
    Write-Host "  To set permanently:" -ForegroundColor Yellow
    Write-Host "    [System.Environment]::SetEnvironmentVariable('GOOGLE_CLIENT_ID', 'your-id', 'User')" -ForegroundColor Gray
    Write-Host ""
    Write-Host "  Get your Google Client ID from:" -ForegroundColor Yellow
    Write-Host "    https://console.cloud.google.com/apis/credentials" -ForegroundColor Cyan
    Write-Host ""
    exit 1
}

Write-Host "  ✅ GOOGLE_CLIENT_ID found: ${googleClientId}" -ForegroundColor Green

# Create a temporary deployment directory to avoid modifying source files
$tempDir = "$PSScriptRoot\.deploy-temp"
if (Test-Path $tempDir) {
    Remove-Item -Recurse -Force $tempDir
}
Copy-Item -Recurse "$PSScriptRoot\frontend" $tempDir

# Replace placeholder in login-overlay.html component (in temp directory)
$loginOverlayPath = "$tempDir\components\login-overlay.html"
if (Test-Path $loginOverlayPath) {
    $loginContent = Get-Content -Path $loginOverlayPath -Raw
    $loginContent = $loginContent -replace '__GOOGLE_CLIENT_ID__', $googleClientId
    Set-Content -Path $loginOverlayPath -Value $loginContent
    Write-Host "  ✅ Google Client ID injected into login-overlay.html" -ForegroundColor Green
} else {
    Write-Host "  ⚠️  login-overlay.html not found, skipping..." -ForegroundColor Yellow
}

# Update firebase.json to use temp directory temporarily
$firebaseConfigPath = "$PSScriptRoot\firebase.json"
$firebaseConfigBackup = "$PSScriptRoot\firebase.json.backup"
if (Test-Path $firebaseConfigPath) {
    Copy-Item $firebaseConfigPath $firebaseConfigBackup
    $firebaseConfig = Get-Content $firebaseConfigPath -Raw | ConvertFrom-Json
    $originalPublic = $firebaseConfig.hosting.public
    $firebaseConfig.hosting.public = ".deploy-temp"
    $firebaseConfig | ConvertTo-Json -Depth 10 | Set-Content $firebaseConfigPath
    Write-Host "  ✅ Using temporary deployment directory (source files protected)" -ForegroundColor Green
}

# ============================================
# STEP 5: CHECK FIREBASE PROJECT
# ============================================
Write-Host ""
Write-Host "[5/6] Checking Firebase project..." -ForegroundColor Yellow

Set-Location -Path $PSScriptRoot

# Get current project
$firebaseProject = firebase use 2>&1 | Select-String "Active Project:" | ForEach-Object { $_ -replace "Active Project: ", "" }
if ([string]::IsNullOrEmpty($firebaseProject)) {
    $firebaseProject = firebase use 2>&1 | Select-Object -First 1
}
Write-Host "  ✅ Project: $firebaseProject" -ForegroundColor Green

# ============================================
# STEP 6: DEPLOY TO FIREBASE HOSTING
# ============================================
Write-Host ""
Write-Host "[6/6] Deploying to Firebase Hosting..." -ForegroundColor Yellow
Write-Host ""
Write-Host "  📦 Deployment includes:" -ForegroundColor Cyan
Write-Host "     - index.html (main entry)" -ForegroundColor Gray
Write-Host "     - 4 HTML components (header, layout, modals, login)" -ForegroundColor Gray
Write-Host "     - 5 JavaScript modules (config, auth, ui, credits, main)" -ForegroundColor Gray
Write-Host "     - 7 CSS modules (variables, base, responsive, etc.)" -ForegroundColor Gray
Write-Host "     - Google Client ID injected (not in source code)" -ForegroundColor Green
Write-Host ""

firebase deploy --only hosting

$deployExitCode = $LASTEXITCODE

# Restore firebase.json and cleanup temp directory
if (Test-Path $firebaseConfigBackup) {
    Move-Item -Force $firebaseConfigBackup $firebaseConfigPath
    Write-Host ""
    Write-Host "  ✅ Restored firebase.json" -ForegroundColor Green
}

if (Test-Path $tempDir) {
    Remove-Item -Recurse -Force $tempDir
    Write-Host "  ✅ Cleaned up temporary files" -ForegroundColor Green
}

if ($deployExitCode -ne 0) {
    Write-Host ""
    Write-Host "  ❌ Deployment failed!" -ForegroundColor Red
    Write-Host "  Common issues:" -ForegroundColor Yellow
    Write-Host "    - Not logged in: Run 'firebase login'" -ForegroundColor Gray
    Write-Host "    - Wrong project: Run 'firebase use <project-id>'" -ForegroundColor Gray
    Write-Host "    - Missing files: Check firebase.json public directory" -ForegroundColor Gray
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
Write-Host "📱 Frontend URL: $hostingUrl" -ForegroundColor Cyan
Write-Host ""

# Deployment summary
Write-Host "📊 Deployment Summary:" -ForegroundColor Cyan
Write-Host "   • Architecture: Component-Based Modular" -ForegroundColor Gray
Write-Host "   • API Backend: $currentApiBase" -ForegroundColor Gray
Write-Host "   • Google Auth: Configured (injected at deployment)" -ForegroundColor Gray
Write-Host "   • Total Files: ~20 (HTML/CSS/JS modules)" -ForegroundColor Gray
Write-Host "   • Source Code: Google Client ID NOT in repository ✓" -ForegroundColor Green
Write-Host ""

Write-Host "🚀 Opening in browser..." -ForegroundColor Yellow
Start-Process $hostingUrl

Write-Host ""
Write-Host "💡 Testing checklist:" -ForegroundColor Cyan
Write-Host "   ✓ Google Sign-In works" -ForegroundColor Gray
Write-Host "   ✓ Keywords load and are selectable" -ForegroundColor Gray
Write-Host "   ✓ Storyboard generation connects to backend" -ForegroundColor Gray
Write-Host "   ✓ Credit system displays correctly" -ForegroundColor Gray
Write-Host "   ✓ All modals and components load" -ForegroundColor Gray
Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "  Deployment Complete!" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
