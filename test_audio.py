"""
Quick test script to verify audio recording works
"""

import sounddevice as sd
import numpy as np
import wave
import tempfile
import os

print("Testing microphone...")
print("Recording 3 seconds...")

# Record
audio = sd.rec(int(3 * 16000), samplerate=16000, channels=1, dtype='float32')
sd.wait()

print("Recording complete!")

# Save to file
temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.wav')
temp_path = temp_file.name
temp_file.close()

print(f"Saving to: {temp_path}")

with wave.open(temp_path, 'wb') as wf:
    wf.setnchannels(1)
    wf.setsampwidth(2)
    wf.setframerate(16000)
    audio_int16 = (audio * 32767).astype(np.int16)
    wf.writeframes(audio_int16.tobytes())

print(f"File saved: {os.path.exists(temp_path)}")
print(f"File size: {os.path.getsize(temp_path)} bytes")

# Test Whisper
print("\nTesting Whisper...")
import whisper
model = whisper.load_model("small")
result = model.transcribe(temp_path, language="or", fp16=False)
print(f"Transcribed: {result['text']}")

# Cleanup
os.remove(temp_path)
print("\nTest complete!")
