"""
Memory Manager for Odia Voice Agent
Handles conversation state, user information persistence, and contradiction detection
"""

import json
import os
from typing import Dict, List, Optional, Any
from datetime import datetime
import config


class MemoryManager:
    def __init__(self, memory_file: str = None):
        self.memory_file = memory_file or config.MEMORY_FILE
        self.conversation_history: List[Dict] = []
        self.user_info: Dict[str, Any] = {}
        self.contradictions: List[Dict] = []
        self.load_memory()
    
    def load_memory(self):
        """Load conversation memory from file"""
        if os.path.exists(self.memory_file):
            try:
                with open(self.memory_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.conversation_history = data.get('history', [])
                    self.user_info = data.get('user_info', {})
                    self.contradictions = data.get('contradictions', [])
            except Exception as e:
                print(f"Error loading memory: {e}")
    
    def save_memory(self):
        """Save conversation memory to file"""
        try:
            data = {
                'history': self.conversation_history[-config.MAX_HISTORY_LENGTH:],
                'user_info': self.user_info,
                'contradictions': self.contradictions,
                'last_updated': datetime.now().isoformat()
            }
            with open(self.memory_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Error saving memory: {e}")
    
    def add_turn(self, user_input: str, agent_response: str, metadata: Dict = None):
        """Add a conversation turn to history"""
        turn = {
            'timestamp': datetime.now().isoformat(),
            'user': user_input,
            'agent': agent_response,
            'metadata': metadata or {}
        }
        self.conversation_history.append(turn)
        self.save_memory()
    
    def update_user_info(self, key: str, value: Any) -> Optional[Dict]:
        """
        Update user information and detect contradictions
        Returns contradiction dict if detected, None otherwise
        """
        if key in self.user_info and self.user_info[key] != value:
            # Contradiction detected
            contradiction = {
                'field': key,
                'old_value': self.user_info[key],
                'new_value': value,
                'timestamp': datetime.now().isoformat()
            }
            self.contradictions.append(contradiction)
            return contradiction
        
        self.user_info[key] = value
        self.save_memory()
        return None
    
    def get_user_info(self, key: str = None) -> Any:
        """Get user information"""
        if key:
            return self.user_info.get(key)
        return self.user_info
    
    def clear_contradictions(self):
        """Clear contradiction list after resolution"""
        self.contradictions = []
        self.save_memory()
    
    def get_recent_history(self, n: int = 5) -> List[Dict]:
        """Get recent conversation turns"""
        return self.conversation_history[-n:]
    
    def get_context_summary(self) -> str:
        """Generate context summary for agent"""
        summary_parts = []
        
        if self.user_info:
            info_str = ", ".join([f"{k}: {v}" for k, v in self.user_info.items()])
            summary_parts.append(f"User Info: {info_str}")
        
        if self.contradictions:
            summary_parts.append(f"Contradictions detected: {len(self.contradictions)}")
        
        if self.conversation_history:
            summary_parts.append(f"Conversation turns: {len(self.conversation_history)}")
        
        return " | ".join(summary_parts) if summary_parts else "No context"
    
    def reset(self):
        """Reset all memory"""
        self.conversation_history = []
        self.user_info = {}
        self.contradictions = []
        self.save_memory()
