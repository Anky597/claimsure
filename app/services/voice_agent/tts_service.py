import io
import os
import soundfile as sf
from kokoro_onnx import Kokoro
import numpy as np

# Paths to the model files (Moved to backend/models)
BACKEND_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../.."))
MODEL_PATH = os.path.join(BACKEND_ROOT, "models", "kokoro-v0_19.onnx")
VOICES_PATH = os.path.join(BACKEND_ROOT, "models", "voices-v1.0.bin")

print(f"Loading Kokoro model from: {MODEL_PATH}")
print(f"Loading Voices from: {VOICES_PATH}")

# Global instance to avoid reloading
_kokoro_instance = None

def get_kokoro():
    global _kokoro_instance
    if _kokoro_instance is None:
        if not os.path.exists(MODEL_PATH) or not os.path.exists(VOICES_PATH):
            raise FileNotFoundError(f"Kokoro model files not found at {MODEL_PATH} or {VOICES_PATH}")
        _kokoro_instance = Kokoro(MODEL_PATH, VOICES_PATH)
    return _kokoro_instance

def text_to_voice_bytes(text: str, voice="af_sarah", speed=1.0, lang="en-us") -> bytes:
    """
    Generate TTS audio using Kokoro and return WAV data as bytes.
    """
    kokoro = get_kokoro()
    samples, sample_rate = kokoro.create(
        text,
        voice=voice,
        speed=speed,
        lang=lang
    )
    
    # Write audio to an in-memory buffer
    buffer = io.BytesIO()
    sf.write(buffer, samples, sample_rate, format='WAV')
    buffer.seek(0)
    
    return buffer.read()
