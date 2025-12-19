"""
Configuration for Hindi Voice Agent System
"""

# Language Configuration
LANGUAGE = "hi"  # Hindi language code
LANGUAGE_NAME = "Hindi"

# STT Configuration
STT_MODEL = "openai/whisper-small"
STT_SAMPLE_RATE = 16000
STT_CHANNELS = 1
RECORDING_DURATION = 5  # seconds
SILENCE_THRESHOLD = 0.01
MAX_SILENCE_DURATION = 2.0  # seconds

# TTS Configuration
# Using Hindi ('hi') for speech synthesis
TTS_LANGUAGE = "hi"  # Hindi
TTS_SLOW = False
TTS_VOLUME = 0.8

# Agent Configuration (Rule-based reasoning)
MAX_ITERATIONS = 10
MAX_TOOL_RETRIES = 3
CONVERSATION_TIMEOUT = 300  # seconds

# Memory Configuration
MEMORY_FILE = "conversation_memory.json"
MAX_HISTORY_LENGTH = 20

# Debug Configuration
DEBUG_MODE = True
LOG_LEVEL = "INFO"
LOG_FILE = "agent.log"

# Audio Configuration
AUDIO_FORMAT = "wav"
TEMP_AUDIO_DIR = "temp_audio"

# Tool Configuration
SCHEMES_DATA_FILE = "data/schemes.json"
