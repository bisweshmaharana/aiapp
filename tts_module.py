"""
Text-to-Speech Module for Odia
Converts text to speech in Odia language
"""

from gtts import gTTS
import os
import tempfile
from typing import Optional
import config


class TTSModule:
    def __init__(self):
        self.language = config.TTS_LANGUAGE
        self.slow = config.TTS_SLOW
    
    def synthesize(self, text: str) -> Optional[str]:
        """
        Synthesize text to speech and save to temporary file
        
        Args:
            text: Text to synthesize in Odia
        
        Returns:
            Path to audio file
        """
        if not text:
            return None
        
        try:
            # Create temporary file
            temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.mp3')
            temp_path = temp_file.name
            temp_file.close()
            
            # Generate speech
            print(f"Synthesizing: {text}")
            tts = gTTS(text=text, lang=self.language, slow=self.slow)
            tts.save(temp_path)
            
            return temp_path
            
        except Exception as e:
            print(f"Error synthesizing speech: {e}")
            return None
    
    def play_audio(self, audio_path: str):
        """
        Play audio file using pygame
        
        Args:
            audio_path: Path to audio file
        """
        try:
            import pygame
            pygame.mixer.init()
            pygame.mixer.music.load(audio_path)
            pygame.mixer.music.play()
            
            # Wait for playback to finish
            while pygame.mixer.music.get_busy():
                pygame.time.Clock().tick(10)
            
            pygame.mixer.quit()
                
        except Exception as e:
            print(f"Error playing audio: {e}")
        finally:
            # Clean up
            try:
                import time
                time.sleep(0.5)  # Wait a bit before deleting
                if os.path.exists(audio_path):
                    os.remove(audio_path)
            except:
                pass
    
    def speak(self, text: str):
        """
        Synthesize and speak text
        
        Args:
            text: Text to speak in Odia
        """
        audio_path = self.synthesize(text)
        if audio_path:
            self.play_audio(audio_path)
    
    def cleanup(self):
        """Cleanup (no longer needed)"""
        pass
