# 🚀 Quick Start Guide - F5-TTS Portuguese

## ✅ Problem Fixed!

The "Failed to load voices" error has been resolved. The backend is now running correctly and the API endpoints are working.

## 🎯 How to Run Everything

### Step 1: Start the Backend Server

Open Terminal #1 and run:
```bash
cd backend
./run.sh
```

You should see:
- ✅ Server running at http://localhost:8000
- ✅ API docs at http://localhost:8000/docs

**Verify it's working:**
```bash
# In another terminal:
curl http://localhost:8000/api/tts/voices
```

### Step 2: Start the Frontend

Open Terminal #2 and run:
```bash
cd frontend

# First time only - install dependencies:
npm install

# Start the development server:
npm run dev
```

The frontend will start at:
- http://localhost:3000 (if using Next.js default)
- http://localhost:5173 (if using Vite)

### Step 3: Open the Application

Open your browser and go to:
- http://localhost:3000 (or the port shown in your terminal)

## 🔍 Troubleshooting

### If you still see "Failed to load voices":

1. **Check backend is running:**
   ```bash
   curl http://localhost:8000/health
   ```
   Should return: `{"status":"healthy",...}`

2. **Check voices endpoint:**
   ```bash
   curl http://localhost:8000/api/tts/voices
   ```
   Should return a JSON array of voices

3. **Check frontend console:**
   - Open browser DevTools (F12)
   - Look for any red errors in Console
   - Check Network tab for failed requests

4. **Restart both services:**
   ```bash
   # Terminal 1 - Backend
   Ctrl+C  # Stop
   ./run.sh  # Start again

   # Terminal 2 - Frontend
   Ctrl+C  # Stop
   npm run dev  # Start again
   ```

## 📋 Current Status

### ✅ Working:
- Backend API server
- All API endpoints (/generate, /voices, /status, etc.)
- CORS configuration
- Frontend environment setup

### ⚠️ Demo Mode:
- TTS model not installed yet (returns mock audio)
- To enable real TTS, follow instructions in SETUP_INSTRUCTIONS.md

## 🎤 Testing the Application

1. **Type Portuguese text** in the text area
2. **Select voice** and emotion
3. **Click "Generate Speech"**
4. The app will generate audio (mock in demo mode)
5. **Play or download** the generated audio

## 📁 Important Files

- **Backend config:** `backend/.env`
- **Frontend config:** `frontend/.env.local`
- **API URL:** http://localhost:8000
- **Frontend URL:** http://localhost:3000 (or 5173)

## 🛠️ If Frontend Package Installation Fails

If `npm install` fails in the frontend:
```bash
# Clear cache and retry
npm cache clean --force
rm -rf node_modules package-lock.json
npm install

# Or use yarn:
yarn install
```

## 📝 Next Steps

Once everything is running:
1. Test the text-to-speech generation
2. Install the full TTS model for real audio (see backend/SETUP_INSTRUCTIONS.md)
3. Customize voices and settings as needed

The application is now ready to use in demo mode! 🎉