# F5-TTS Portuguese Text-to-Speech Application

## Project Overview
Build a web application that integrates the F5-TTS-pt-br model to convert Brazilian Portuguese text into speech, with a user-friendly interface for text input and MP3 audio file download.

## Phase 1: Environment Setup & Dependencies

### Backend Setup
- [ ] Create Python virtual environment (python3.8+)
- [ ] Install core dependencies:
  - [ ] `pip install f5-tts`
  - [ ] `pip install safetensors`
  - [ ] `pip install torch` (with CUDA/MPS support if available)
  - [ ] `pip install ffmpeg-python`
  - [ ] `pip install num2words`
  - [ ] `pip install fastapi uvicorn`
  - [ ] `pip install python-multipart`
  - [ ] `pip install pydantic`
  - [ ] `pip install aiofiles`
- [ ] Install FFmpeg system dependency
- [ ] Download F5-TTS-pt-br model from HuggingFace
- [ ] Create `.env` file for configuration

### Frontend Setup
- [ ] Initialize React/Next.js project
- [ ] Install dependencies:
  - [ ] `axios` or `fetch` for API calls
  - [ ] `tailwindcss` for styling
  - [ ] `react-hook-form` for form handling
  - [ ] `react-audio-player` for audio preview
  - [ ] `file-saver` for download functionality

## Phase 2: Backend Development

### Model Integration
- [ ] Create `models/tts_model.py` - TTS model wrapper class
  - [ ] Initialize F5-TTS agent with model configuration
  - [ ] Implement text preprocessing (number to words conversion)
  - [ ] Add text chunking for long inputs (5-9 second segments)
  - [ ] Create reference audio management system
- [ ] Create `utils/audio_utils.py` - Audio processing utilities
  - [ ] WAV to MP3 conversion function
  - [ ] Audio file validation
  - [ ] Temporary file management

### API Development
- [ ] Create `main.py` - FastAPI application
  - [ ] Initialize FastAPI app with CORS middleware
  - [ ] Configure static file serving for audio downloads
- [ ] Create `api/routes/tts.py` - TTS endpoints
  - [ ] `POST /api/tts/generate` - Main TTS generation endpoint
    - [ ] Accept text input (with validation)
    - [ ] Optional: speaker emotion parameter
    - [ ] Optional: reference audio selection
    - [ ] Return audio file ID or URL
  - [ ] `GET /api/tts/download/{file_id}` - Download generated audio
  - [ ] `GET /api/tts/status/{job_id}` - Check generation status
  - [ ] `GET /api/tts/voices` - List available reference voices
- [ ] Create `api/models/schemas.py` - Pydantic models
  - [ ] TTSRequest schema
  - [ ] TTSResponse schema
  - [ ] ErrorResponse schema

### Background Processing
- [ ] Implement async task queue (using `asyncio` or `celery`)
  - [ ] Queue management for TTS requests
  - [ ] Progress tracking for long texts
  - [ ] Error handling and retry logic
- [ ] Create `workers/tts_worker.py`
  - [ ] Process TTS generation jobs
  - [ ] Handle file cleanup after download

### Data Management
- [ ] Create `data/reference_voices/` directory structure
  - [ ] Add default reference voice samples
  - [ ] Organize by speaker and emotion
- [ ] Implement temporary file cleanup strategy
  - [ ] Auto-delete after 1 hour
  - [ ] Storage quota management

## Phase 3: Frontend Development

### UI Components
- [ ] Create `components/Layout.tsx` - Main application layout
  - [ ] Header with app title and info
  - [ ] Footer with credits
- [ ] Create `components/TextInput.tsx` - Text input component
  - [ ] Textarea with character counter
  - [ ] Text preprocessing preview
  - [ ] Language detection (optional)
- [ ] Create `components/VoiceSelector.tsx` - Voice/emotion selection
  - [ ] Dropdown for voice selection
  - [ ] Emotion selector (happy, sad, neutral, etc.)
  - [ ] Preview reference audio button
- [ ] Create `components/AudioPlayer.tsx` - Audio preview/download
  - [ ] Play/pause controls
  - [ ] Download as MP3 button
  - [ ] Waveform visualization (optional)
- [ ] Create `components/GenerationStatus.tsx` - Progress indicator
  - [ ] Loading spinner
  - [ ] Progress bar for long texts
  - [ ] Error message display

### Pages
- [ ] Create `pages/index.tsx` - Main application page
  - [ ] Integrate all components
  - [ ] Form submission logic
  - [ ] API integration
- [ ] Create `pages/api-docs.tsx` - API documentation (optional)
- [ ] Create `pages/about.tsx` - About page with model info

### State Management
- [ ] Implement React Context or Zustand for:
  - [ ] Current generation status
  - [ ] Generated audio history
  - [ ] User preferences
- [ ] Add local storage for:
  - [ ] Recent text inputs
  - [ ] Preferred voice settings

### API Integration
- [ ] Create `services/api.ts` - API client
  - [ ] TTS generation request
  - [ ] File download handling
  - [ ] Error handling with retry logic
- [ ] Create `hooks/useTTS.ts` - Custom React hook
  - [ ] Handle TTS generation lifecycle
  - [ ] Manage loading states
  - [ ] Cache generated audio

## Phase 4: Features & Enhancements

### Core Features
- [ ] Text validation and sanitization
  - [ ] Maximum character limit (e.g., 5000 chars)
  - [ ] Profanity filter (optional)
  - [ ] Smart punctuation for better speech flow
- [ ] Batch processing for long texts
  - [ ] Split text into optimal chunks
  - [ ] Concatenate audio segments
  - [ ] Progress tracking
- [ ] Multiple output formats
  - [ ] MP3 (primary)
  - [ ] WAV
  - [ ] OGG

### Advanced Features
- [ ] User accounts and history (optional)
  - [ ] Save generated audio
  - [ ] Text-to-speech history
  - [ ] Custom voice profiles
- [ ] Voice cloning from user audio (optional)
  - [ ] Upload reference audio
  - [ ] Voice validation
  - [ ] Privacy considerations
- [ ] Real-time streaming (optional)
  - [ ] WebSocket connection
  - [ ] Stream audio chunks
  - [ ] Lower latency

### Performance Optimizations
- [ ] Implement caching strategy
  - [ ] Cache repeated text requests
  - [ ] CDN for static audio files
- [ ] GPU optimization
  - [ ] Batch processing on GPU
  - [ ] Model quantization
- [ ] Rate limiting
  - [ ] Per-user request limits
  - [ ] Queue management

## Phase 5: Testing

### Backend Testing
- [ ] Unit tests for TTS model wrapper
- [ ] API endpoint tests
- [ ] Audio conversion tests
- [ ] Load testing with multiple concurrent requests

### Frontend Testing
- [ ] Component unit tests
- [ ] Integration tests
- [ ] E2E tests with Cypress/Playwright
- [ ] Accessibility testing

### System Testing
- [ ] Test with various text lengths
- [ ] Test different emotions and voices
- [ ] Test error scenarios
- [ ] Performance benchmarking

## Phase 6: Deployment

### Backend Deployment
- [ ] Containerize with Docker
  - [ ] Create Dockerfile
  - [ ] Multi-stage build for smaller images
  - [ ] Include FFmpeg in container
- [ ] Set up CI/CD pipeline
  - [ ] GitHub Actions or GitLab CI
  - [ ] Automated testing
  - [ ] Docker image building
- [ ] Deploy to cloud provider
  - [ ] AWS EC2/ECS with GPU support
  - [ ] Google Cloud Run
  - [ ] Azure Container Instances

### Frontend Deployment
- [ ] Build optimization
  - [ ] Code splitting
  - [ ] Asset optimization
- [ ] Deploy to:
  - [ ] Vercel (for Next.js)
  - [ ] Netlify
  - [ ] AWS S3 + CloudFront

### Infrastructure
- [ ] Set up monitoring
  - [ ] Application logs
  - [ ] Performance metrics
  - [ ] Error tracking (Sentry)
- [ ] Configure auto-scaling
- [ ] Set up backup strategy

## Phase 7: Documentation & Launch

### Documentation
- [ ] API documentation with Swagger/OpenAPI
- [ ] User guide with examples
- [ ] Developer documentation
- [ ] Deployment guide

### Security
- [ ] Implement authentication (if needed)
- [ ] Add rate limiting
- [ ] Secure file upload/download
- [ ] HTTPS configuration
- [ ] Input sanitization

### Launch Checklist
- [ ] Performance testing complete
- [ ] Security audit passed
- [ ] Documentation published
- [ ] Monitoring configured
- [ ] Backup system tested
- [ ] Legal/license compliance verified

## Technical Stack Summary

### Backend
- **Language**: Python 3.8+
- **Framework**: FastAPI
- **TTS Model**: F5-TTS-pt-br
- **Audio Processing**: FFmpeg, pydub
- **Task Queue**: Celery/AsyncIO
- **Database**: PostgreSQL/SQLite (for history)

### Frontend
- **Framework**: React/Next.js
- **Styling**: TailwindCSS
- **State Management**: Context API/Zustand
- **HTTP Client**: Axios
- **Build Tool**: Vite/Next.js

### Infrastructure
- **Container**: Docker
- **Cloud**: AWS/GCP/Azure
- **CDN**: CloudFront/Cloudflare
- **Monitoring**: Prometheus/Grafana
- **CI/CD**: GitHub Actions

## Estimated Timeline
- Phase 1-2: 1 week (Backend core)
- Phase 3: 1 week (Frontend)
- Phase 4: 1 week (Features)
- Phase 5: 3-4 days (Testing)
- Phase 6-7: 3-4 days (Deployment & Documentation)

**Total: ~3-4 weeks for MVP**

## Notes
- The F5-TTS model requires CC-BY-NC-4.0 license compliance
- Consider GPU requirements for production deployment
- Reference audio quality significantly impacts output quality
- Text chunking is crucial for optimal results (5-9 second segments)