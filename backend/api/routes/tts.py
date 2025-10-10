"""
TTS API routes
"""

import os
import uuid
from datetime import datetime
from typing import List
from pathlib import Path

from fastapi import APIRouter, HTTPException, BackgroundTasks, Response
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
    Generate speech from text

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
    # TODO: Load actual voices from reference_voices directory
    # For now, return sample data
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
            voice_id="male_01",
            name="João",
            language="pt-BR",
            gender="male",
            emotions=[VoiceEmotion.NEUTRAL, VoiceEmotion.HAPPY],
            sample_url="/samples/male_01.mp3",
        ),
        VoiceInfo(
            voice_id="female_01",
            name="Maria",
            language="pt-BR",
            gender="female",
            emotions=[VoiceEmotion.NEUTRAL, VoiceEmotion.HAPPY, VoiceEmotion.SAD],
            sample_url="/samples/female_01.mp3",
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

    # TODO: Actually stop the background task if running

    return {"message": f"Job {job_id} cancelled successfully"}


async def process_tts_job(
    job_id: str,
    text: str,
    voice_id: str,
    emotion: VoiceEmotion,
    format: str,
    speed: float,
):
    """
    Background task to process TTS generation using F5-TTS
    """
    import subprocess
    import asyncio
    from pathlib import Path

    try:
        # Update job status to processing
        if job_id in jobs_status:
            jobs_status[job_id]["status"] = "processing"
            jobs_status[job_id]["progress"] = 10

        # Configuration
        model_path = os.getenv(
            "MODEL_PATH",
            "/Users/gabriel/Projects/tts/F5-TTS-pt-br/pt-br/model_last.safetensors",
        )
        device = os.getenv("DEVICE", "cpu")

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

        # Use F5-TTS CLI to generate audio
        # CRITICAL FIX: Use actual Portuguese audio and matching text
        portuguese_ref_audio = "./data/reference_voices/portuguese_ref.mp3"
        portuguese_ref_text = "Olá, meu nome é assistente de voz. Eu falo português brasileiro fluentemente."

        cmd = [
            "python",
            "-m",
            "f5_tts.infer.infer_cli",
            "--model",
            "F5TTS_v1_Base",
            "--ckpt_file",
            model_path,
            "--gen_text",
            text,
            "--output_dir",
            "./temp",
            "--output_file",
            f"{job_id}.wav",
            "--device",
            device,
            # Use Portuguese reference audio and text
            "--ref_audio",
            portuguese_ref_audio,
            "--ref_text",
            portuguese_ref_text,
        ]

        # Check if custom voice exists (must have Portuguese audio and matching text!)
        custom_ref_audio = f"./data/reference_voices/{voice_id}.wav"
        custom_ref_text_file = f"./data/reference_voices/{voice_id}.txt"

        if Path(custom_ref_audio).exists() and Path(custom_ref_text_file).exists():
            # Use custom Portuguese voice
            custom_ref_text = (
                Path(custom_ref_text_file).read_text(encoding="utf-8").strip()
            )
            # Update the command with custom audio
            for i, arg in enumerate(cmd):
                if arg == "--ref_audio":
                    cmd[i + 1] = custom_ref_audio
                elif arg == "--ref_text":
                    cmd[i + 1] = custom_ref_text

        # Update progress
        if job_id in jobs_status:
            jobs_status[job_id]["progress"] = 50

        # Run TTS generation
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=120,  # 2 minute timeout
        )

        if result.returncode != 0:
            raise Exception(f"TTS generation failed: {result.stderr}")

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

    except subprocess.TimeoutExpired:
        if job_id in jobs_status:
            jobs_status[job_id].update(
                {"status": "failed", "error": "TTS generation timed out"}
            )
    except Exception as e:
        # Update job status to failed
        if job_id in jobs_status:
            jobs_status[job_id].update({"status": "failed", "error": str(e)})
