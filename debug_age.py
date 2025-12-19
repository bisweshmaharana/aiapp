
import re
from memory_manager import MemoryManager

def test_extraction():
    print("Testing Age Extraction Logic...")
    
    # regex from agent_core.py
    patterns = [
        "68",
        "68 years", 
        "68 वर्ष",
        "meri umar 68 hai",
        "I am 68",
        "68 hu mai"
    ]
    
    for text in patterns:
        age_match = re.search(r'(\d+)\s*(?:वर्ष|years?|year)?', text, re.IGNORECASE)
        if age_match:
            print(f"✅ Input: '{text}' -> Extracted: {age_match.group(1)}")
        else:
            print(f"❌ Input: '{text}' -> Failed!")

    print("\nTesting Memory Update...")
    mem = MemoryManager("test_mem.json")
    mem.reset()
    
    # Update age
    res = mem.update_user_info('age', 68)
    print(f"Update Result (should be None): {res}")
    print(f"Stored Age: {mem.get_user_info('age')}")
    
    # Update again (same value)
    res = mem.update_user_info('age', 68)
    print(f"Update Result (should be None): {res}")
    
    # Update contradiction
    res = mem.update_user_info('age', 25)
    print(f"Update Result (should be contradiction dict): {res}")

if __name__ == "__main__":
    test_extraction()
