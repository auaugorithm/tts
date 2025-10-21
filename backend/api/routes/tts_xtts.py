"""
TTS API routes using Coqui XTTS-v2
"""

import os
import uuid
from datetime import datetime
from typing import List
from pathlib import Path

from fastapi import APIRouter, HTTPException, BackgroundTasks
from fastapi.responses import FileResponse

from api.models.schemas import (
    TTSRequest,
    TTSResponse,
    VoiceInfo,
    ErrorResponse,
    JobStatusResponse,
    VoiceEmotion,
)

router = APIRouter()

# Temporary in-memory storage for job tracking (replace with Redis in production)
jobs_status = {}


@router.post("/generate", response_model=TTSResponse)
async def generate_speech(request: TTSRequest, background_tasks: BackgroundTasks):
    """
    Generate speech from text using XTTS-v2

    Args:
        request: TTS generation request with text and parameters

    Returns:
        TTSResponse with job ID and status
    """
    try:
        # Generate unique job ID
        job_id = str(uuid.uuid4())

        # Create job entry
        job_data = {
            "job_id": job_id,
            "status": "pending",
            "created_at": datetime.utcnow().isoformat(),
            "request": request.dict(),
        }

        jobs_status[job_id] = job_data

        # Add background task for TTS generation
        background_tasks.add_task(
            process_tts_job,
            job_id=job_id,
            text=request.text,
            voice_id=request.voice_id,
            emotion=request.emotion,
            format=request.format,
            speed=request.speed,
        )

        return TTSResponse(
            job_id=job_id,
            status="pending",
            message="Job queued for processing",
            created_at=job_data["created_at"],
        )

    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Failed to create TTS job: {str(e)}"
        )


@router.get("/status/{job_id}", response_model=JobStatusResponse)
async def get_job_status(job_id: str):
    """
    Check the status of a TTS generation job

    Args:
        job_id: Unique job identifier

    Returns:
        Current job status and result if completed
    """
    if job_id not in jobs_status:
        raise HTTPException(status_code=404, detail=f"Job {job_id} not found")

    job_data = jobs_status[job_id]

    response = JobStatusResponse(
        job_id=job_id,
        status=job_data["status"],
        progress=job_data.get("progress"),
        estimated_time_remaining=job_data.get("eta"),
    )

    if job_data["status"] == "completed":
        response.result = TTSResponse(
            job_id=job_id,
            status="completed",
            audio_url=job_data.get("audio_url"),
            duration_seconds=job_data.get("duration"),
            message="Audio generated successfully",
            created_at=job_data["created_at"],
        )

    return response


@router.get("/download/{file_id}")
async def download_audio(file_id: str):
    """
    Download generated audio file

    Args:
        file_id: Audio file identifier (usually job_id + extension)

    Returns:
        Audio file
    """
    # Construct file path
    file_path = Path(f"./generated_audio/{file_id}")

    if not file_path.exists():
        raise HTTPException(status_code=404, detail=f"Audio file {file_id} not found")

    # Determine media type based on extension
    extension = file_path.suffix.lower()
    media_types = {".mp3": "audio/mpeg", ".wav": "audio/wav", ".ogg": "audio/ogg"}

    media_type = media_types.get(extension, "application/octet-stream")

    return FileResponse(path=file_path, media_type=media_type, filename=file_path.name)


@router.get("/voices", response_model=List[VoiceInfo])
async def list_voices():
    """
    Get list of available voices

    Returns:
        List of available voices with their properties
    """
    # Return available voices for XTTS-v2
    voices = [
        VoiceInfo(
            voice_id="default",
            name="Padrão",
            language="pt-BR",
            gender="neutral",
            emotions=[e for e in VoiceEmotion],
            sample_url="/samples/default.mp3",
        ),
        VoiceInfo(
            voice_id="clone",
            name="Clone de Voz",
            language="pt-BR",
            gender="neutral",
            emotions=[VoiceEmotion.NEUTRAL],
            sample_url="/samples/clone.mp3",
            description="Use sua própria voz como referência"
        ),
    ]

    return voices


@router.delete("/job/{job_id}")
async def cancel_job(job_id: str):
    """
    Cancel a pending or running TTS job

    Args:
        job_id: Job identifier to cancel

    Returns:
        Cancellation status
    """
    if job_id not in jobs_status:
        raise HTTPException(status_code=404, detail=f"Job {job_id} not found")

    job_data = jobs_status[job_id]

    if job_data["status"] in ["completed", "failed"]:
        return {"message": f"Job {job_id} already {job_data['status']}, cannot cancel"}

    # Mark job as cancelled
    job_data["status"] = "cancelled"

    return {"message": f"Job {job_id} cancelled successfully"}


# Global TTS instance (lazy loaded)
_tts_instance = None


def get_tts_instance():
    """Get or create the global TTS instance"""
    global _tts_instance
    if _tts_instance is None:
        import torch
        # Set environment variable to auto-accept license
        os.environ["COQUI_TOS_AGREED"] = "1"

        from TTS.api import TTS

        # Get device
        device = "cuda" if torch.cuda.is_available() else "mps" if torch.backends.mps.is_available() else "cpu"

        # Initialize TTS with XTTS-v2
        print(f"Loading XTTS-v2 model on {device}...")
        _tts_instance = TTS("tts_models/multilingual/multi-dataset/xtts_v2").to(device)
        print("XTTS-v2 model loaded successfully!")

    return _tts_instance


async def process_tts_job(
    job_id: str,
    text: str,
    voice_id: str,
    emotion: VoiceEmotion,
    format: str,
    speed: float,
):
    """
    Background task to process TTS generation using XTTS-v2
    """
    import subprocess
    from pathlib import Path

    try:
        # Update job status to processing
        if job_id in jobs_status:
            jobs_status[job_id]["status"] = "processing"
            jobs_status[job_id]["progress"] = 10

        # Output paths
        temp_wav = f"./temp/{job_id}.wav"
        # Ensure format is a string (not enum)
        format_str = format.value if hasattr(format, "value") else str(format)
        final_output = f"./generated_audio/{job_id}.{format_str}"

        # Ensure directories exist
        Path("./temp").mkdir(exist_ok=True)
        Path("./generated_audio").mkdir(exist_ok=True)

        # Update progress
        if job_id in jobs_status:
            jobs_status[job_id]["progress"] = 30

        # Get TTS instance
        tts = get_tts_instance()

        # Update progress
        if job_id in jobs_status:
            jobs_status[job_id]["progress"] = 50

        # Check if custom voice exists
        custom_ref_audio = f"./data/reference_voices/{voice_id}.wav"

        if voice_id != "default" and Path(custom_ref_audio).exists():
            # Use voice cloning with custom reference
            print(f"Using voice cloning with {custom_ref_audio}")
            tts.tts_to_file(
                text=text,
                file_path=temp_wav,
                speaker_wav=custom_ref_audio,
                language="pt"  # Portuguese
            )
        else:
            # Use default XTTS voice for Portuguese
            print("Using default XTTS voice")
            # Try to use the trimmed Portuguese audio as default reference
            default_ref = "./data/reference_voices/portuguese_real.wav"
            if Path(default_ref).exists():
                tts.tts_to_file(
                    text=text,
                    file_path=temp_wav,
                    speaker_wav=default_ref,
                    language="pt"  # Portuguese
                )
            else:
                # Fallback to no reference
                tts.tts_to_file(
                    text=text,
                    file_path=temp_wav,
                    language="pt"  # Portuguese
                )

        # Update progress
        if job_id in jobs_status:
            jobs_status[job_id]["progress"] = 80

        # Convert format if needed
        if format_str != "wav":
            # Use ffmpeg to convert
            convert_cmd = [
                "ffmpeg",
                "-i",
                temp_wav,
                "-y",  # Overwrite output
                final_output,
            ]
            subprocess.run(convert_cmd, check=True, capture_output=True)
        else:
            # Just move the file
            import shutil

            shutil.move(temp_wav, final_output)

        # Get audio duration
        try:
            probe_cmd = [
                "ffprobe",
                "-v",
                "error",
                "-show_entries",
                "format=duration",
                "-of",
                "default=noprint_wrappers=1:nokey=1",
                final_output,
            ]
            duration_result = subprocess.run(probe_cmd, capture_output=True, text=True)
            duration = (
                float(duration_result.stdout.strip()) if duration_result.stdout else 5.0
            )
        except:
            duration = 5.0  # Default duration if probe fails

        # Update job status
        if job_id in jobs_status:
            jobs_status[job_id].update(
                {
                    "status": "completed",
                    "progress": 100,
                    "audio_url": f"/audio/{job_id}.{format_str}",
                    "duration": duration,
                }
            )

    except Exception as e:
        # Update job status to failed
        if job_id in jobs_status:
            jobs_status[job_id].update({"status": "failed", "error": str(e)})