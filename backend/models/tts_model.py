"""
F5-TTS Model Wrapper
Handles TTS model initialization and text-to-speech generation
"""

import os
import re
from typing import Optional, Tuple, List
from pathlib import Path

import torch
import numpy as np
from num2words import num2words


class F5TTSModel:
    """
    Wrapper for F5-TTS Portuguese model
    """

    def __init__(
        self,
        model_path: Optional[str] = None,
        device: Optional[str] = None,
        vocoder: str = "vocos"
    ):
        """
        Initialize the F5-TTS model

        Args:
            model_path: Path to the model checkpoint file
            device: Device to run model on (cpu, cuda, mps)
            vocoder: Vocoder to use for audio synthesis
        """
        self.model_path = model_path or os.getenv(
            "MODEL_PATH",
            "./models/F5-TTS-pt-br.safetensors"
        )

        # Determine device
        if device:
            self.device = device
        else:
            if torch.cuda.is_available():
                self.device = "cuda"
            elif torch.backends.mps.is_available():
                self.device = "mps"
            else:
                self.device = "cpu"

        self.vocoder = vocoder
        self.model = None
        self.agent = None

        print(f"Initializing F5-TTS on device: {self.device}")

    def load_model(self):
        """
        Load the F5-TTS model
        """
        try:
            from f5_tts.api import F5TTS

            # Initialize the F5-TTS instance
            self.agent = F5TTS(
                model="F5TTS_v1_Base",
                ckpt_file=self.model_path,
                vocab_file="",  # Will use default
                device=self.device
            )

            self.model = self.agent
            print("F5-TTS model loaded successfully")

        except Exception as e:
            print(f"Error loading F5-TTS model: {e}")
            raise

    def preprocess_text(self, text: str) -> str:
        """
        Preprocess text for TTS generation

        Args:
            text: Input text

        Returns:
            Preprocessed text
        """
        # Convert numbers to words in Portuguese
        text = self._convert_numbers_to_words(text)

        # Normalize whitespace
        text = ' '.join(text.split())

        # Add punctuation if missing at the end
        if text and text[-1] not in '.!?':
            text += '.'

        # Add commas for better pauses (simple heuristic)
        text = self._add_pauses(text)

        return text

    def _convert_numbers_to_words(self, text: str) -> str:
        """
        Convert numbers to words in Portuguese

        Args:
            text: Text containing numbers

        Returns:
            Text with numbers converted to words
        """
        def replace_number(match):
            number = match.group()
            try:
                # Convert to Portuguese words
                return num2words(int(number), lang='pt_BR')
            except:
                return number

        # Replace integers
        text = re.sub(r'\b\d+\b', replace_number, text)

        # Handle decimals
        text = re.sub(
            r'\b(\d+)[.,](\d+)\b',
            lambda m: f"{num2words(int(m.group(1)), lang='pt_BR')} vírgula {num2words(int(m.group(2)), lang='pt_BR')}",
            text
        )

        return text

    def _add_pauses(self, text: str) -> str:
        """
        Add strategic commas for better speech flow

        Args:
            text: Input text

        Returns:
            Text with added pauses
        """
        # Add commas after conjunctions if not present
        conjunctions = ['e', 'mas', 'porém', 'contudo', 'todavia', 'entretanto']
        for conj in conjunctions:
            pattern = f'\\b{conj}\\b(?![,.])'
            text = re.sub(pattern, f'{conj},', text, flags=re.IGNORECASE)

        return text

    def chunk_text(self, text: str, max_seconds: int = 8) -> List[str]:
        """
        Split text into chunks for optimal TTS generation

        Args:
            text: Input text
            max_seconds: Maximum seconds per chunk (5-9 recommended)

        Returns:
            List of text chunks
        """
        # Estimate ~150 words per minute for Portuguese
        words_per_chunk = int((max_seconds / 60) * 150)

        # Split by sentences first
        sentences = re.split(r'(?<=[.!?])\s+', text)

        chunks = []
        current_chunk = []
        current_word_count = 0

        for sentence in sentences:
            sentence_words = sentence.split()
            sentence_word_count = len(sentence_words)

            if current_word_count + sentence_word_count <= words_per_chunk:
                current_chunk.append(sentence)
                current_word_count += sentence_word_count
            else:
                if current_chunk:
                    chunks.append(' '.join(current_chunk))
                current_chunk = [sentence]
                current_word_count = sentence_word_count

        # Add remaining chunk
        if current_chunk:
            chunks.append(' '.join(current_chunk))

        return chunks

    def generate_speech(
        self,
        text: str,
        reference_audio: str,
        output_path: str,
        emotion: Optional[str] = None,
        speed: float = 1.0
    ) -> Tuple[bool, str]:
        """
        Generate speech from text

        Args:
            text: Text to convert to speech
            reference_audio: Path to reference audio file
            output_path: Path to save generated audio
            emotion: Optional emotion for speech
            speed: Speech speed multiplier

        Returns:
            Success status and output path or error message
        """
        try:
            if not self.agent:
                self.load_model()

            # Preprocess text
            processed_text = self.preprocess_text(text)

            # Chunk text if necessary
            chunks = self.chunk_text(processed_text)

            if len(chunks) == 1:
                # Single chunk generation
                self._generate_single(
                    chunks[0],
                    reference_audio,
                    output_path,
                    emotion
                )
            else:
                # Multiple chunk generation
                self._generate_multiple(
                    chunks,
                    reference_audio,
                    output_path,
                    emotion
                )

            # Apply speed adjustment if needed
            if speed != 1.0:
                self._adjust_speed(output_path, speed)

            return True, output_path

        except Exception as e:
            return False, str(e)

    def _generate_single(
        self,
        text: str,
        reference_audio: str,
        output_path: str,
        emotion: Optional[str] = None
    ):
        """
        Generate speech for a single text chunk
        """
        try:
            # Ensure temp directory exists
            Path("./temp").mkdir(exist_ok=True)

            # Generate speech using F5-TTS API
            audio_result = self.agent.generate(
                text=text,
                ref_audio=reference_audio if reference_audio and Path(reference_audio).exists() else None,
                ref_text="",  # Will be extracted from reference audio
                save_path=output_path
            )

            print(f"Generated audio saved to: {output_path}")

        except Exception as e:
            print(f"Error generating speech: {e}")
            # Fallback: create a dummy file for testing
            Path(output_path).touch()
            raise

    def _generate_multiple(
        self,
        chunks: List[str],
        reference_audio: str,
        output_path: str,
        emotion: Optional[str] = None
    ):
        """
        Generate and concatenate speech for multiple text chunks
        """
        from pydub import AudioSegment

        temp_files = []
        combined = AudioSegment.empty()

        try:
            for i, chunk in enumerate(chunks):
                temp_output = f"./temp/chunk_{i}.wav"
                self._generate_single(chunk, reference_audio, temp_output, emotion)
                temp_files.append(temp_output)

                # Load and append audio
                audio = AudioSegment.from_wav(temp_output)
                combined += audio

            # Save combined audio
            combined.export(output_path, format="wav")

        finally:
            # Cleanup temp files
            for temp_file in temp_files:
                Path(temp_file).unlink(missing_ok=True)

    def _adjust_speed(self, audio_path: str, speed: float):
        """
        Adjust the speed of generated audio

        Args:
            audio_path: Path to audio file
            speed: Speed multiplier (0.5 to 2.0)
        """
        from pydub import AudioSegment

        # Load audio
        audio = AudioSegment.from_file(audio_path)

        # Adjust speed (simple approach)
        # Note: For production, use a proper time-stretching algorithm
        if speed != 1.0:
            # Change frame rate to adjust speed
            sound_with_altered_frame_rate = audio._spawn(
                audio.raw_data,
                overrides={
                    "frame_rate": int(audio.frame_rate * speed)
                }
            )
            # Convert back to normal frame rate
            adjusted = sound_with_altered_frame_rate.set_frame_rate(audio.frame_rate)
            adjusted.export(audio_path, format=audio_path.split('.')[-1])

    def get_available_voices(self) -> List[dict]:
        """
        Get list of available reference voices

        Returns:
            List of voice configurations
        """
        voices = []
        voice_dir = Path("./data/reference_voices")

        if voice_dir.exists():
            for voice_file in voice_dir.glob("*.wav"):
                # Parse voice file name (expected format: speaker_emotion.wav)
                parts = voice_file.stem.split('_')

                voice_info = {
                    "id": voice_file.stem,
                    "name": parts[0] if parts else "Unknown",
                    "emotion": parts[1] if len(parts) > 1 else "neutral",
                    "path": str(voice_file)
                }
                voices.append(voice_info)

        return voices


# Singleton instance
_tts_model = None


def get_tts_model() -> F5TTSModel:
    """
    Get or create TTS model instance

    Returns:
        F5TTSModel instance
    """
    global _tts_model
    if _tts_model is None:
        _tts_model = F5TTSModel()
    return _tts_model