"""
Main Entry Point for Hindi Voice Agent
"""

import os
import sys
import logging
from datetime import datetime

import config
from stt_module import STTModule
from tts_module import TTSModule
from agent_core import AgentCore
from memory_manager import MemoryManager
from tools.tool_registry import ToolRegistry


def setup_logging():
    """Setup logging configuration"""
    logging.basicConfig(
        level=getattr(logging, config.LOG_LEVEL),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(config.LOG_FILE),
            logging.StreamHandler()
        ]
    )
    return logging.getLogger(__name__)


def main():
    logger = setup_logging()
    logger.info("Starting Odia Voice Agent System")
    
    print("=" * 60)
    print("हिंदी सरकारी योजना सहायक")
    print("Hindi Government Scheme Assistant")
    print("=" * 60)
    
    # Initialize components
    try:
        print("\nInitializing system components...")
        
        # Initialize memory manager
        print("Loading memory manager...")
        memory = MemoryManager()
        
        # Initialize tool registry
        print("Loading tools...")
        tools = ToolRegistry()
        
        # Initialize agent core
        print("Loading agent...")
        agent = AgentCore(memory, tools)
        
        # Initialize STT module
        print("Loading speech recognition...")
        stt = STTModule()
        
        # Initialize TTS module
        print("Loading speech synthesis...")
        tts = TTSModule()
        
        print("\n✓ System ready!")
        print("\nInstructions:")
        print("- Speak in Hindi when prompted")
        print("- Press Ctrl+C to exit")
        print("- Debug logs are saved to", config.LOG_FILE)
        print()
        
        # Welcome message
        welcome_msg = "नमस्ते! मैं आपको सरकारी योजनाएं खोजने में मदद करूंगा। आप क्या खोज रहे हैं?"
        print(f"Agent: {welcome_msg}")
        tts.speak(welcome_msg)
        
        # Main conversation loop
        conversation_active = True
        
        while conversation_active:
            try:
                # Listen to user
                print("\n[Listening...]")
                user_input = stt.listen_and_transcribe(use_vad=True)
                
                if not user_input:
                    error_msg = "मुझे सुनाई नहीं दिया। कृपया फिर से कहें।"
                    print(f"Agent: {error_msg}")
                    tts.speak(error_msg)
                    continue
                
                print(f"User: {user_input}")
                logger.info(f"User input: {user_input}")
                
                # Check for exit commands
                exit_keywords = ["बंद करो", "बाहर जाओ", "धन्यवाद", "exit", "quit", "bye"]
                if any(keyword in user_input.lower() for keyword in exit_keywords):
                    goodbye_msg = "धन्यवाद! फिर मिलेंगे।"
                    print(f"Agent: {goodbye_msg}")
                    tts.speak(goodbye_msg)
                    break
                
                # Extract user information from input
                agent.extract_user_info(user_input)
                
                # Process user input through agent
                print("\n[Processing...]")
                response = agent.process_user_input(user_input)
                
                print(f"Agent: {response}")
                logger.info(f"Agent response: {response}")
                
                # Save conversation turn
                memory.add_turn(user_input, response)
                
                # Speak response
                tts.speak(response)
                
            except KeyboardInterrupt:
                print("\n\nInterrupted by user")
                break
            except Exception as e:
                logger.error(f"Error in conversation loop: {e}", exc_info=True)
                error_msg = "मैं क्षमाप्रार्थी हूँ, कुछ गलत हो गया। कृपया पुन: प्रयास करें।"
                print(f"Agent: {error_msg}")
                tts.speak(error_msg)
        
        # Cleanup
        print("\nShutting down...")
        tts.cleanup()
        logger.info("System shutdown complete")
        
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        print(f"\nFatal error: {e}")
        print("Please check the log file for details:", config.LOG_FILE)
        sys.exit(1)


if __name__ == "__main__":
    main()
