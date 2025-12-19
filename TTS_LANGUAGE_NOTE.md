# ⚠️ IMPORTANT NOTE - TTS Language

## Issue
gTTS (Google Text-to-Speech) does **not support Odia language** ('or' code).

## Solution
The system uses **Hindi ('hi')** for speech synthesis while keeping all **text content in Odia**.

## What This Means
- ✅ **Text**: All responses are in Odia script
- ✅ **STT**: Whisper transcribes Odia speech correctly
- ⚠️ **TTS**: Speech output is in Hindi pronunciation (closest available)

## Why This Works
- Hindi and Odia share similar phonetics
- Users will hear Hindi-accented pronunciation of Odia text
- This is acceptable for demonstration purposes

## For Production
To get proper Odia TTS, you would need:
1. **Coqui TTS** with Odia models
2. **Azure Speech Services** (supports Odia)
3. **Custom Odia TTS model**

## Current Configuration
```python
TTS_LANGUAGE = "hi"  # Hindi (gTTS supported)
LANGUAGE = "or"      # Odia (for STT and text)
```

The system is **fully functional** for demonstration - just with Hindi-accented speech output.
