"""
Pydantic models for API request/response validation
"""

from typing import Optional, List, Literal
from pydantic import BaseModel, Field, validator
from enum import Enum


class VoiceEmotion(str, Enum):
    """Available voice emotions"""
    NEUTRAL = "neutral"
    HAPPY = "happy"
    SAD = "sad"
    ANGRY = "angry"
    SURPRISED = "surprised"
    FEARFUL = "fearful"


class AudioFormat(str, Enum):
    """Supported audio output formats"""
    MP3 = "mp3"
    WAV = "wav"
    OGG = "ogg"


class TTSRequest(BaseModel):
    """Text-to-Speech generation request"""
    text: str = Field(
        ...,
        min_length=1,
        max_length=5000,
        description="Text to convert to speech"
    )
    voice_id: Optional[str] = Field(
        default="default",
        description="ID of the reference voice to use"
    )
    emotion: Optional[VoiceEmotion] = Field(
        default=VoiceEmotion.NEUTRAL,
        description="Emotion for speech generation"
    )
    format: Optional[AudioFormat] = Field(
        default=AudioFormat.MP3,
        description="Output audio format"
    )
    speed: Optional[float] = Field(
        default=1.0,
        ge=0.5,
        le=2.0,
        description="Speech speed (0.5 to 2.0)"
    )

    @validator('text')
    def validate_text(cls, v):
        """Clean and validate input text"""
        # Remove excessive whitespace
        v = ' '.join(v.split())
        if len(v) < 1:
            raise ValueError("Text cannot be empty")
        return v

    class Config:
        json_schema_extra = {
            "example": {
                "text": "Olá, este é um teste de síntese de voz em português.",
                "voice_id": "default",
                "emotion": "neutral",
                "format": "mp3",
                "speed": 1.0
            }
        }


class TTSResponse(BaseModel):
    """Text-to-Speech generation response"""
    job_id: str = Field(..., description="Unique job identifier")
    status: Literal["pending", "processing", "completed", "failed"] = Field(
        ..., description="Current job status"
    )
    audio_url: Optional[str] = Field(
        None, description="URL to download the generated audio"
    )
    duration_seconds: Optional[float] = Field(
        None, description="Duration of generated audio in seconds"
    )
    message: Optional[str] = Field(
        None, description="Additional information or error message"
    )
    created_at: str = Field(..., description="Timestamp of job creation")

    class Config:
        json_schema_extra = {
            "example": {
                "job_id": "550e8400-e29b-41d4-a716-446655440000",
                "status": "completed",
                "audio_url": "/audio/550e8400-e29b-41d4-a716-446655440000.mp3",
                "duration_seconds": 4.5,
                "message": "Audio generated successfully",
                "created_at": "2024-01-20T12:00:00Z"
            }
        }


class VoiceInfo(BaseModel):
    """Information about available voices"""
    voice_id: str = Field(..., description="Unique voice identifier")
    name: str = Field(..., description="Human-readable voice name")
    language: str = Field(..., description="Voice language")
    gender: Optional[str] = Field(None, description="Voice gender")
    emotions: List[VoiceEmotion] = Field(
        ..., description="Available emotions for this voice"
    )
    sample_url: Optional[str] = Field(
        None, description="URL to voice sample audio"
    )

    class Config:
        json_schema_extra = {
            "example": {
                "voice_id": "brazilian_male_01",
                "name": "João",
                "language": "pt-BR",
                "gender": "male",
                "emotions": ["neutral", "happy", "sad"],
                "sample_url": "/samples/brazilian_male_01.mp3"
            }
        }


class ErrorResponse(BaseModel):
    """Error response model"""
    error: str = Field(..., description="Error type")
    message: str = Field(..., description="Error message")
    details: Optional[dict] = Field(None, description="Additional error details")

    class Config:
        json_schema_extra = {
            "example": {
                "error": "validation_error",
                "message": "Text exceeds maximum length",
                "details": {"max_length": 5000, "provided_length": 6000}
            }
        }


class JobStatusResponse(BaseModel):
    """Job status check response"""
    job_id: str
    status: Literal["pending", "processing", "completed", "failed"]
    progress: Optional[float] = Field(
        None, ge=0, le=100, description="Progress percentage"
    )
    estimated_time_remaining: Optional[float] = Field(
        None, description="Estimated time remaining in seconds"
    )
    result: Optional[TTSResponse] = Field(
        None, description="Result if job is completed"
    )