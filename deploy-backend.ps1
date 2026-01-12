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
# STEP 3: CHECK GCP PROJECT & FIRESTORE/IAM
# ============================================
Write-Host ""
Write-Host "[3/5] Checking GCP project and Firestore/IAM..." -ForegroundColor Yellow

$PROJECT_ID = gcloud config get-value project 2>$null
if ([string]::IsNullOrEmpty($PROJECT_ID)) {
    Write-Host "  ❌ No project set!" -ForegroundColor Red
    Write-Host "  Run: gcloud config set project YOUR_PROJECT_ID" -ForegroundColor Yellow
    exit 1
}
Write-Host "  ✅ Project: $PROJECT_ID" -ForegroundColor Green

# ============================================
# SUBSTEP 3a: CHECK FIRESTORE API STATUS
# ============================================
Write-Host ""
Write-Host "  Checking Firestore API..." -ForegroundColor Gray

# Check if Firestore API is enabled (more reliable than databases list)
$firestoreStatus = gcloud services list --enabled --filter=firestore 2>$null
if ($LASTEXITCODE -eq 0 -and $firestoreStatus -match "firestore") {
    Write-Host "  ✅ Firestore API - Enabled" -ForegroundColor Green
} else {
    Write-Host "  ⚠️ Firestore API not enabled - User credits will use in-memory fallback" -ForegroundColor Yellow
    Write-Host "     Enable at: https://console.cloud.google.com/apis/library/firestore.googleapis.com" -ForegroundColor Gray
}

# ============================================
# SUBSTEP 3b: CHECK IAM PERMISSIONS FOR CLOUD RUN
# ============================================
Write-Host ""
Write-Host "  Checking IAM permissions for user credits..." -ForegroundColor Gray

# Get Cloud Run service account
$CLOUD_RUN_SA = "$PROJECT_ID-compute@developer.gserviceaccount.com"

Write-Host "  Service Account: $CLOUD_RUN_SA" -ForegroundColor Gray

# Check current IAM roles
$iamCheck = gcloud projects get-iam-policy $PROJECT_ID `
    --flatten="bindings[].members" `
    --filter="bindings.role:datastore OR bindings.role:firebaserules" `
    --format="table(bindings.role, bindings.members)" 2>$null

if ($iamCheck -match $CLOUD_RUN_SA) {
    Write-Host "  ✅ Service Account has Datastore permissions" -ForegroundColor Green
} else {
    Write-Host "  ⚠️ Service Account missing Datastore permissions!" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "  Adding Datastore User role..." -ForegroundColor Yellow

    try {
        gcloud projects add-iam-policy-binding $PROJECT_ID `
            --member="serviceAccount:$CLOUD_RUN_SA" `
            --role="roles/datastore.user" `
            --quiet 2>&1 | Out-Null

        Write-Host "  ✅ Datastore User role added successfully!" -ForegroundColor Green
        Write-Host "  NOTE: Changes may take 60 seconds to propagate" -ForegroundColor Cyan
    } catch {
        Write-Host "  ❌ Failed to add IAM role:" -ForegroundColor Red
        Write-Host "     $($_.Exception.Message)" -ForegroundColor Gray
        Write-Host ""
        Write-Host "  To fix manually, run:" -ForegroundColor Yellow
        Write-Host "  gcloud projects add-iam-policy-binding $PROJECT_ID \" -ForegroundColor White
        Write-Host "    --member=serviceAccount:$CLOUD_RUN_SA \" -ForegroundColor White
        Write-Host "    --role=roles/datastore.user" -ForegroundColor White
    }
}

# ============================================
# SUBSTEP 3c: CHECK FIREBASE PROJECT LINK
# ============================================
Write-Host ""
Write-Host "  Checking Firebase project link..." -ForegroundColor Gray

try {
    $firebaseCheck = gcloud firebase projects list 2>$null | Where-Object { $_ -match $PROJECT_ID }
    if ($firebaseCheck) {
        Write-Host "  ✅ Firebase project linked" -ForegroundColor Green
    } else {
        Write-Host "  ⚠️ Firebase project not linked (optional)" -ForegroundColor Yellow
        Write-Host "     Link at: https://console.firebase.google.com/" -ForegroundColor Gray
    }
} catch {
    Write-Host "  ⚠️ Could not verify Firebase link" -ForegroundColor Yellow
}

# ============================================
# STEP 4: DEPLOY TO CLOUD RUN
# ============================================
Write-Host ""
Write-Host "[4/5] Deploying to Cloud Run..." -ForegroundColor Yellow
Write-Host "  This may take 2-5 minutes..." -ForegroundColor Gray
Write-Host ""

# Build environment variables string
$envVars = "GROK_API_KEY=$env:MY_GROK_KEY,GEMINI_API_KEY=$env:MY_GEMINI_KEY"

# Add GOOGLE_CLIENT_ID for OAuth token verification
$envVars += ",GOOGLE_CLIENT_ID=564440783008-38upbdbim2lv4ipq6la18mq0bfnotlg2.apps.googleusercontent.com"

if (-not [string]::IsNullOrEmpty($env:STRIPE_SECRET_KEY)) {
    $envVars += ",STRIPE_SECRET_KEY=$env:STRIPE_SECRET_KEY"
    Write-Host "  ✅ STRIPE_SECRET_KEY will be included" -ForegroundColor Green
} else {
    Write-Host "  ⚠️ STRIPE_SECRET_KEY not set - credits system will be disabled!" -ForegroundColor Yellow
}
if (-not [string]::IsNullOrEmpty($env:STRIPE_WEBHOOK_SECRET)) {
    $envVars += ",STRIPE_WEBHOOK_SECRET=$env:STRIPE_WEBHOOK_SECRET"
    Write-Host "  ✅ STRIPE_WEBHOOK_SECRET will be included" -ForegroundColor Green
}
if (-not [string]::IsNullOrEmpty($env:GEO_RESTRICT_ENABLED)) {
    $envVars += ",GEO_RESTRICT_ENABLED=$env:GEO_RESTRICT_ENABLED"
}

Write-Host ""
Write-Host "  Environment variables to deploy:" -ForegroundColor Gray
Write-Host "  - GROK_API_KEY: Set" -ForegroundColor Gray
Write-Host "  - GEMINI_API_KEY: Set" -ForegroundColor Gray
Write-Host "  - GOOGLE_CLIENT_ID: Set" -ForegroundColor Gray
if (-not [string]::IsNullOrEmpty($env:STRIPE_SECRET_KEY)) {
    Write-Host "  - STRIPE_SECRET_KEY: Set" -ForegroundColor Gray
}
Write-Host ""

# Navigate to backend directory
Set-Location -Path "$PSScriptRoot\backend"

# Deploy to the correct service name (lunar-storyboard-backend)
gcloud run deploy lunar-storyboard-backend `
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

$SERVICE_URL = gcloud run services describe lunar-storyboard-backend --region asia-southeast1 --format "value(status.url)"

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
try {
    $health = Invoke-RestMethod -Uri "$SERVICE_URL/health" -Method GET
    Write-Host "  ✅ Status: $($health.status)" -ForegroundColor Green
} catch {
    Write-Host "  ❌ Health check failed!" -ForegroundColor Red
}

Write-Host ""
Write-Host "Test 2: Keywords API" -ForegroundColor Gray
try {
    $keywords = Invoke-RestMethod -Uri "$SERVICE_URL/keywords/random?count=3" -Method GET
    Write-Host "  ✅ Got $($keywords.keywords.Count) keywords" -ForegroundColor Green
} catch {
    Write-Host "  ❌ Keywords API failed!" -ForegroundColor Red
}

Write-Host ""
Write-Host "Test 3: Credit Packs API (Stripe)" -ForegroundColor Gray
try {
    $packs = Invoke-RestMethod -Uri "$SERVICE_URL/credits/packs" -Method GET
    if ($packs.packs -and $packs.packs.Count -gt 0) {
        Write-Host "  ✅ Got $($packs.packs.Count) credit packs - Stripe is working!" -ForegroundColor Green
        foreach ($pack in $packs.packs) {
            Write-Host "     - $($pack.credits) credits @ $($pack.price)" -ForegroundColor Gray
        }
    } else {
        Write-Host "  ⚠️ No credit packs returned" -ForegroundColor Yellow
    }
} catch {
    Write-Host "  ❌ Credit Packs API failed - Stripe module may not be loaded!" -ForegroundColor Red
    Write-Host "     Make sure STRIPE_SECRET_KEY is set correctly" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "  Deployment Complete!" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "API Base URL: $SERVICE_URL" -ForegroundColor White
Write-Host ""

# Return to original directory
Set-Location -Path "$PSScriptRoot"
