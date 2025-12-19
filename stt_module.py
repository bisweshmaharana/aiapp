"""
Speech-to-Text Module for Odia
Uses Whisper model for Odia speech recognition
"""

import whisper
import sounddevice as sd
import numpy as np
import wave
import os
import tempfile
from typing import Optional
import config


class STTModule:
    def __init__(self, model_name: str = None):
        self.model_name = model_name or config.STT_MODEL
        self.model = None
        self.sample_rate = config.STT_SAMPLE_RATE
        self.channels = config.STT_CHANNELS
        self._load_model()
    
    def _load_model(self):
        """Load Whisper model"""
        try:
            print(f"Loading STT model: {self.model_name}")
            self.model = whisper.load_model("small")
            print("STT model loaded successfully")
        except Exception as e:
            print(f"Error loading STT model: {e}")
            raise
    
    def record_audio(self, duration: int = None) -> np.ndarray:
        """
        Record audio from microphone
        
        Args:
            duration: Recording duration in seconds (None for voice activity detection)
        
        Returns:
            Audio data as numpy array
        """
        duration = duration or config.RECORDING_DURATION
        
        print(f"Recording for {duration} seconds...")
        audio_data = sd.rec(
            int(duration * self.sample_rate),
            samplerate=self.sample_rate,
            channels=self.channels,
            dtype='float32'
        )
        sd.wait()
        print("Recording complete")
        
        return audio_data
    
    def record_with_vad(self) -> np.ndarray:
        """
        Record audio with voice activity detection
        Stops recording after silence is detected
        """
        print("Listening... (speak now)")
        
        chunk_duration = 0.5  # seconds
        chunk_samples = int(chunk_duration * self.sample_rate)
        audio_chunks = []
        silence_duration = 0
        recording_started = False
        
        while True:
            chunk = sd.rec(
                chunk_samples,
                samplerate=self.sample_rate,
                channels=self.channels,
                dtype='float32'
            )
            sd.wait()
            
            # Check if voice is present
            volume = np.abs(chunk).mean()
            
            if volume > config.SILENCE_THRESHOLD:
                recording_started = True
                silence_duration = 0
                audio_chunks.append(chunk)
            elif recording_started:
                audio_chunks.append(chunk)
                silence_duration += chunk_duration
                
                if silence_duration >= config.MAX_SILENCE_DURATION:
                    print("Silence detected, stopping recording")
                    break
        
        if audio_chunks:
            return np.concatenate(audio_chunks)
        return np.array([])
    
    def transcribe(self, audio_data: np.ndarray) -> Optional[str]:
        """
        Transcribe audio to text in Odia
        
        Args:
            audio_data: Audio data as numpy array
        
        Returns:
            Transcribed text in Odia
        """
        if audio_data.size == 0:
            return None
        
        # Save audio to temporary file
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.wav')
        temp_path = temp_file.name
        temp_file.close()
        
        try:
            # Write audio to WAV file
            with wave.open(temp_path, 'wb') as wf:
                wf.setnchannels(self.channels)
                wf.setsampwidth(2)
                wf.setframerate(self.sample_rate)
                audio_int16 = (audio_data * 32767).astype(np.int16)
                wf.writeframes(audio_int16.tobytes())
            
            # Verify file was created
            if not os.path.exists(temp_path):
                print(f"Error: Audio file was not created at {temp_path}")
                return None
            
            print(f"Audio saved to: {temp_path}")
            
            # Transcribe using Whisper
            print("Transcribing audio...")
            result = self.model.transcribe(
                temp_path,
                language=config.LANGUAGE,
                fp16=False
            )
            
            text = result['text'].strip()
            print(f"Transcribed: {text}")
            return text
            
        except Exception as e:
            print(f"Error transcribing audio: {e}")
            import traceback
            traceback.print_exc()
            return None
        finally:
            # Clean up temporary file
            try:
                if os.path.exists(temp_path):
                    os.remove(temp_path)
            except Exception as e:
                print(f"Error removing temp file: {e}")
    
    def listen_and_transcribe(self, use_vad: bool = True) -> Optional[str]:
        """
        Record audio and transcribe in one step
        
        Args:
            use_vad: Use voice activity detection
        
        Returns:
            Transcribed text
        """
        if use_vad:
            audio_data = self.record_with_vad()
        else:
            audio_data = self.record_audio()
        
        return self.transcribe(audio_data)
