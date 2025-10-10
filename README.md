# F5-TTS Portuguese Text-to-Speech Application

A web application that integrates the F5-TTS Portuguese model to convert Brazilian Portuguese text into natural-sounding speech, with a user-friendly interface for text input and audio file download.

## Features

- 🎙️ High-quality Portuguese text-to-speech conversion using F5-TTS model
- 🎭 Multiple voice options with emotional expressions (happy, sad, neutral, etc.)
- 📝 Support for text up to 5000 characters
- 🎵 Multiple audio output formats (MP3, WAV, OGG)
- ⚡ Real-time generation progress tracking
- 🎧 In-browser audio preview
- 💾 Direct download of generated audio files
- 🔧 Adjustable speech speed (0.5x to 2.0x)

## Tech Stack

### Backend
- **Python 3.8+** - Core programming language
- **FastAPI** - Modern web framework for building APIs
- **F5-TTS** - Portuguese text-to-speech model
- **PyTorch** - Deep learning framework
- **FFmpeg** - Audio processing
- **Uvicorn** - ASGI server

### Frontend
- **Next.js 14** - React framework
- **TypeScript** - Type-safe JavaScript
- **Tailwind CSS** - Utility-first CSS framework
- **Axios** - HTTP client
- **React Hook Form** - Form management
- **Framer Motion** - Animation library

## Prerequisites

- Python 3.8 or higher
- Node.js 18 or higher
- FFmpeg installed on your system
- 8GB+ RAM recommended
- GPU optional but recommended for faster processing

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd tts
```

### 2. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Download the F5-TTS model
# Place the model file in backend/models/F5-TTS-pt-br.safetensors

# Copy environment variables
cp .env.example .env

# Edit .env with your configuration
```

### 3. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Create environment file
echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env.local
```

## Running the Application

### Start Backend Server

```bash
cd backend
python main.py
```

The API will be available at `http://localhost:8000`
API documentation at `http://localhost:8000/docs`

### Start Frontend Development Server

```bash
cd frontend
npm run dev
```

The application will be available at `http://localhost:3000`

## Usage

1. Open your browser and navigate to `http://localhost:3000`
2. Enter Portuguese text in the text area (up to 5000 characters)
3. Select voice, emotion, and speed settings
4. Click "Generate Speech" to create the audio
5. Preview the generated audio using the built-in player
6. Download the audio file in your preferred format

## Project Structure

```
tts/
├── backend/
│   ├── api/              # API routes and models
│   ├── models/           # TTS model wrapper
│   ├── utils/            # Utility functions
│   ├── data/             # Reference voices
│   └── main.py           # FastAPI application
├── frontend/
│   ├── components/       # React components
│   ├── pages/           # Next.js pages
│   ├── services/        # API services
│   ├── styles/          # CSS styles
│   └── hooks/           # Custom React hooks
├── TODO.md              # Implementation roadmap
└── README.md           # This file
```

## API Endpoints

- `POST /api/tts/generate` - Generate speech from text
- `GET /api/tts/status/{job_id}` - Check generation status
- `GET /api/tts/download/{file_id}` - Download audio file
- `GET /api/tts/voices` - List available voices
- `DELETE /api/tts/job/{job_id}` - Cancel generation job

## Development

### Running Tests

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm run test
```

### Building for Production

```bash
# Backend
cd backend
docker build -t f5-tts-backend .

# Frontend
cd frontend
npm run build
```

## Deployment

See the `TODO.md` file for detailed deployment instructions including Docker containerization and cloud deployment options.

## Configuration

Key configuration options in `backend/.env`:

- `MODEL_PATH` - Path to F5-TTS model file
- `DEVICE` - Computing device (cpu/cuda/mps)
- `MAX_TEXT_LENGTH` - Maximum input text length
- `CORS_ORIGINS` - Allowed frontend origins
- `MAX_REQUESTS_PER_MINUTE` - Rate limiting

## Troubleshooting

### FFmpeg not found
Install FFmpeg:
- Ubuntu/Debian: `sudo apt-get install ffmpeg`
- macOS: `brew install ffmpeg`
- Windows: Download from [ffmpeg.org](https://ffmpeg.org/)

### Model loading issues
- Ensure the model file is in the correct location
- Check file permissions
- Verify sufficient RAM/GPU memory

### Audio generation fails
- Check text length (max 5000 characters)
- Ensure reference audio files exist
- Verify FFmpeg is properly installed

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a pull request

## License

This project uses the F5-TTS model which is licensed under CC-BY-NC-4.0. Please ensure compliance with the license terms for commercial use.

## Acknowledgments

- F5-TTS model by FirstPixel
- Training data from Mozilla Common Voice
- Built with FastAPI and Next.js

## Support

For issues and questions, please open an issue in the GitHub repository.