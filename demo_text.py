"""
Simple Demo Mode - Text-based interaction for testing
Run this instead of main.py if you have installation issues
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from agent_core import AgentCore
from memory_manager import MemoryManager
from tools.tool_registry import ToolRegistry


def main():
    print("=" * 60)
    print("ଓଡ଼ିଆ ସରକାରୀ ଯୋଜନା ସହାୟକ (Text Demo Mode)")
    print("Odia Government Scheme Assistant (Text Demo)")
    print("=" * 60)
    print("\nNOTE: This is a text-based demo for testing the agentic logic.")
    print("For full voice interaction, install Whisper and gTTS.\n")
    
    # Initialize components
    try:
        print("Initializing system...")
        memory = MemoryManager()
        tools = ToolRegistry()
        agent = AgentCore(memory, tools)
        print("✓ System ready!\n")
        
        # Welcome message
        welcome_msg = "ନମସ୍କାର! ମୁଁ ଆପଣଙ୍କୁ ସରକାରୀ ଯୋଜନା ଖୋଜିବାରେ ସାହାଯ୍ୟ କରିବି। ଆପଣ କ'ଣ ଖୋଜୁଛନ୍ତି?"
        print(f"Agent: {welcome_msg}")
        print("(Hello! I will help you find government schemes. What are you looking for?)\n")
        
        # Main conversation loop
        while True:
            try:
                # Get user input
                user_input = input("You (in Odia or English): ").strip()
                
                if not user_input:
                    continue
                
                # Check for exit
                exit_keywords = ["exit", "quit", "bye", "ବନ୍ଦ", "ଧନ୍ୟବାଦ ବନ୍ଦ"]
                if any(keyword in user_input.lower() for keyword in exit_keywords):
                    goodbye_msg = "ଧନ୍ୟବାଦ! ଆଉ ଦେଖା ହେବ।"
                    print(f"\nAgent: {goodbye_msg}")
                    print("(Thank you! See you again.)\n")
                    break
                
                # Extract user information
                agent.extract_user_info(user_input)
                
                # Process through agent
                print("\n[Processing...]")
                response = agent.process_user_input(user_input)
                
                # Display response
                print(f"\nAgent: {response}\n")
                
                # Save conversation
                memory.add_turn(user_input, response)
                
            except KeyboardInterrupt:
                print("\n\nExiting...")
                break
            except Exception as e:
                print(f"\nError: {e}")
                print("Please try again.\n")
        
    except Exception as e:
        print(f"\nFatal error: {e}")
        print("Please check the installation.\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
