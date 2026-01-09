# Character Generator - Cloud Run Deployment

A character consistency prompt generator with AI-powered image analysis (Grok Vision) and image generation (Gemini).

## 📁 Project Structure

```
character-generator-cloudrun/
├── backend/
│   ├── app.py              # Flask API server
│   ├── requirements.txt    # Python dependencies
│   ├── Dockerfile          # Container configuration
│   └── .gcloudignore       # Deployment excludes
├── frontend/
│   └── index.html          # Standalone web interface
├── .env.example            # Environment variables template
└── README.md               # This file
```

## 🚀 Quick Start

### Prerequisites

1. **Python 3.11+** for local development
2. **Google Cloud CLI** for deployment - [Install Guide](https://cloud.google.com/sdk/docs/install)
3. **API Keys:**
   - Grok API Key (from [x.ai](https://x.ai))
   - Gemini API Key (from [Google AI Studio](https://aistudio.google.com))

### Local Development

1. **Set up environment variables:**
   ```powershell
   cd backend
   $env:GROK_API_KEY = "your-grok-api-key"
   $env:GEMINI_API_KEY = "your-gemini-api-key"
   ```

2. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

3. **Run the server:**
   ```powershell
   python app.py
   ```

4. **Open the frontend:**
   - Open `frontend/index.html` in your browser
   - Or use a local server: `python -m http.server 3000 -d frontend`

## ☁️ Deploy to Google Cloud Run

### One-Time Setup

1. **Install Google Cloud CLI:**
   - Download from: https://cloud.google.com/sdk/docs/install
   - Run the installer (Windows) or follow platform instructions

2. **Initialize and authenticate:**
   ```powershell
   gcloud init
   gcloud auth login
   gcloud config set project gen-lang-client-0588247855
   ```

3. **Enable required APIs:**
   ```powershell
   gcloud services enable run.googleapis.com
   gcloud services enable cloudbuild.googleapis.com
   ```

### Deploy the Backend

```powershell
cd backend

gcloud run deploy character-generator-api `
  --source . `
  --region asia-southeast1 `
  --allow-unauthenticated `
  --set-env-vars "GROK_API_KEY=your-grok-key,GEMINI_API_KEY=your-gemini-key" `
  --memory 512Mi `
  --timeout 300
```

> **Note:** Replace `your-grok-key` and `your-gemini-key` with your actual API keys.

### After Deployment

1. **Copy your Cloud Run URL** (shown after deployment, looks like `https://character-generator-api-xxxxxxxxxx-as.a.run.app`)

2. **Update the frontend:**
   - Open `frontend/index.html`
   - Find the `API_BASE` configuration near line 790
   - Replace `http://localhost:8080` with your Cloud Run URL

3. **Host the frontend:**
   - **Option A:** Open the HTML file directly in your browser
   - **Option B:** Deploy to Firebase Hosting (see below)
   - **Option C:** Upload to any static hosting service

## 🔥 Optional: Deploy Frontend to Firebase Hosting

```powershell
# Install Firebase CLI
npm install -g firebase-tools

# Login and initialize
firebase login
firebase init hosting

# Deploy
firebase deploy --only hosting
```

## 📋 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | API info and available endpoints |
| `/health` | GET | Health check (for Cloud Run) |
| `/test` | GET | Test Grok API connectivity |
| `/analyze` | POST | Analyze image with Grok Vision |
| `/generate-image` | POST | Generate images with Gemini |

## 🔧 Troubleshooting

### "GROK_API_KEY not configured"
- Check that environment variables are set correctly
- For Cloud Run, verify with: `gcloud run services describe character-generator-api --region asia-southeast1`

### CORS errors in browser
- The backend allows all origins by default
- If issues persist, check browser console for specific error messages

### Cloud Run deployment fails
- Ensure Docker is not running locally (can conflict)
- Check Cloud Build logs: `gcloud builds list`

## 💰 Cost Estimate

- **Cloud Run:** Free tier includes 2 million requests/month
- **Cloud Build:** Free tier includes 120 build-minutes/day
- **External APIs:** Billed by Grok/Gemini based on usage

## 📄 License

MIT License - Feel free to use and modify!
