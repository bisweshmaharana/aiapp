"""
Core Agent System
Implements Planner → Executor → Evaluator agentic loop
# Reload trigger for schemes.json update
"""

import json
from typing import Dict, List, Any, Optional
from enum import Enum
import config
from memory_manager import MemoryManager
from tools.tool_registry import ToolRegistry


class AgentState(Enum):
    IDLE = "idle"
    PLANNING = "planning"
    EXECUTING = "executing"
    EVALUATING = "evaluating"
    WAITING_INPUT = "waiting_input"
    COMPLETED = "completed"
    FAILED = "failed"


class AgentCore:
    def __init__(self, memory_manager: MemoryManager, tool_registry: ToolRegistry):
        self.memory = memory_manager
        self.tools = tool_registry
        self.state = AgentState.IDLE
        self.current_goal = None
        self.plan = []
        self.execution_results = []
        self.iteration_count = 0
    
    def _reason_and_plan(self, user_input: str, user_info: Dict, contradictions: List) -> Dict:
        """
        LLM Reasoning Module (Rule-based implementation for demonstration)
        In production, this would call an actual LLM API
        """
        # Rule-based reasoning for demonstration
        missing_fields = []
        
        # Check if user is selecting a scheme (Context: Schemes were just shown)
        history = self.memory.get_recent_history(1)
        last_msg = history[0]['agent'] if history else ""
        if ("योजनाओं के लिए पात्र हैं" in last_msg) and user_input.strip().isdigit():
            idx = int(user_input.strip())
            import re
            match = re.search(f"{idx}\\.\\s*(.*?):", last_msg)
            if match:
                scheme_name = match.group(1).strip()
                # Find URL in schemes.json
                try:
                    with open('data/schemes.json', 'r', encoding='utf-8') as f:
                        data = json.load(f)
                        for s in data['schemes']:
                            if s['name'] == scheme_name or s.get('name_en') == scheme_name:
                                url = s.get('url', 'https://india.gov.in')
                                return {
                                    "analysis": "योजना का लिंक",
                                    "missing_info": [],
                                    "next_action": "completed",
                                    "tool_to_use": None,
                                    "tool_params": {},
                                    "response_to_user": f"🔗 {scheme_name} वेबसाइट: <a href='{url}' target='_blank'>{url}</a>"
                                }
                except Exception as e:
                    print(f"Error finding scheme URL: {e}")

        # Check what information we have
        if not user_info.get('age'):
            missing_fields.append('age')
        if not user_info.get('income'):
            missing_fields.append('income')
        if not user_info.get('occupation'):
            missing_fields.append('occupation')
        if not user_info.get('location'):
            missing_fields.append('location')
        
        # If we have contradictions, prioritize resolving them
        if contradictions:
            return {
                "analysis": "विरोधाभास पाया गया",
                "missing_info": [],
                "next_action": "ask_clarification",
                "tool_to_use": None,
                "tool_params": {},
                "response_to_user": "कृपया पुष्टि करें"
            }
        
        # If we have enough information, check eligibility
        if not missing_fields:
            return {
                "analysis": "पात्रता जांच करें",
                "missing_info": [],
                "next_action": "check_eligibility",
                "tool_to_use": "check_eligibility",
                "tool_params": {"user_info": user_info},
                "response_to_user": "आपकी जानकारी की जांच कर रहे हैं..."
            }
        
        # Ask for missing information
        if 'age' in missing_fields:
            question = "आपकी उम्र क्या है?"
        elif 'income' in missing_fields:
            question = "आपकी वार्षिक आय कितनी है?"
        elif 'occupation' in missing_fields:
            question = "आपका पेशा क्या है?"
        else:
            question = "आप कहां रहते हैं?"
        
        return {
            "analysis": "जानकारी आवश्यक",
            "missing_info": missing_fields,
            "next_action": "ask_info",
            "tool_to_use": None,
            "tool_params": {},
            "response_to_user": question
        }
    
    def create_plan(self, user_input: str) -> List[Dict]:
        """
        Planner: Analyze user input and create action plan
        Uses rule-based reasoning for demonstration
        """
        self.state = AgentState.PLANNING
        
        # Get context from memory
        user_info = self.memory.get_user_info()
        contradictions = self.memory.contradictions
        
        # Use reasoning module to create plan
        plan = self._reason_and_plan(user_input, user_info, contradictions)
        
        self.plan = [plan]
        return self.plan
    
    def execute(self) -> Dict:
        """
        Executor: Execute the planned action
        """
        self.state = AgentState.EXECUTING
        
        if not self.plan:
            return {"status": "no_plan", "result": None}
        
        current_step = self.plan[0]
        
        # If no tool to use, just return the response
        if not current_step.get("tool_to_use"):
            return {
                "status": "no_tool",
                "result": current_step.get("response_to_user", ""),
                "response": current_step.get("response_to_user", "")
            }
        
        # Execute tool
        tool_name = current_step["tool_to_use"]
        tool_params = current_step.get("tool_params", {})
        
        print(f"Executing tool: {tool_name} with params: {tool_params}")
        
        result = self.tools.execute_tool(tool_name, **tool_params)
        
        self.execution_results.append({
            "tool": tool_name,
            "params": tool_params,
            "result": result
        })
        
        return {
            "status": "success",
            "result": result,
            "response": current_step.get("response_to_user", "")
        }
    
    def evaluate(self, execution_result: Dict) -> Dict:
        """
        Evaluator: Evaluate execution results and determine next steps
        Uses rule-based evaluation for demonstration
        """
        self.state = AgentState.EVALUATING
        
        # Rule-based evaluation
        if execution_result.get("status") == "success":
            result = execution_result.get("result")
            
            # Check for tool error (Propagate error to user)
            if isinstance(result, dict) and 'error' in result:
                 return {
                    "goal_met": False,
                    "evaluation": f"Error: {result['error']}",
                    "next_step": "completed", # Stop, do not loop on error
                    "response_to_user": f"Error occurred: {result['error']}"
                }
            
            # If we got schemes, goal is met
            if isinstance(result, list) and len(result) > 0:
                count = len(result)
                response_text = f"आपकी जानकारी की जांच कर रहे हैं... आप {count} योजनाओं के लिए पात्र हैं:\n"
                
                for idx, scheme in enumerate(result, 1):
                    benefits = scheme.get('benefits', '')
                    desc = scheme.get('description', '')
                    # Use provided URL in schemes info if possible, referencing number
                    response_text += f"{idx}. {scheme['name']}: {desc} ({benefits})\n"
                
                response_text += "\nक्या आपको इनमें से किसी के बारे में और जानकारी चाहिए?"

                return {
                    "goal_met": True,
                    "evaluation": "योजना मिली",
                    "next_step": "completed",
                    "response_to_user": response_text
                }
            # No schemes found
            elif isinstance(result, list) and len(result) == 0:
                return {
                    "goal_met": False,
                    "evaluation": "कोई योजना नहीं मिली",
                    "next_step": "completed",
                    "response_to_user": "खेद है, आपकी जानकारी के अनुसार कोई योजना नहीं मिली।"
                }
        
        # If asking for info, not yet complete
        if execution_result.get("status") == "no_tool":
            return {
                "goal_met": False,
                "evaluation": "जानकारी संग्रह",
                "next_step": "continue",
                "response_to_user": ""
            }
        
        # Default: continue
        return {
            "goal_met": False,
            "evaluation": "जारी रखें",
            "next_step": "continue",
            "response_to_user": ""
        }
    
    def process_user_input(self, user_input: str) -> str:
        """
        Main processing loop: Plan → Execute → Evaluate
        """
        self.iteration_count = 0
        
        while self.iteration_count < config.MAX_ITERATIONS:
            self.iteration_count += 1
            
            # Step 1: Plan
            plan = self.create_plan(user_input)
            current_step = plan[0]
            
            # Check for contradictions
            if self.memory.contradictions:
                contradiction = self.memory.contradictions[-1]
                response = f"मुझे दिख रहा है कि आपने पहले {contradiction['field']} को {contradiction['old_value']} बताया था, लेकिन अब {contradiction['new_value']} बता रहे हैं। कौन सा सही है?"
                self.memory.clear_contradictions()
                return response
            
            # Step 2: Execute
            execution_result = self.execute()
            
            # Step 3: Evaluate
            evaluation = self.evaluate(execution_result)
            
            # Prepare response
            response_parts = []
            
            if execution_result.get("response"):
                response_parts.append(execution_result["response"])
            
            if evaluation.get("response_to_user"):
                response_parts.append(evaluation["response_to_user"])
            
            # Format results if available
            if execution_result.get("result") and isinstance(execution_result["result"], list):
                schemes = execution_result["result"]
                if schemes:
                    response_parts.append(f"\nआप {len(schemes)} योजनाओं के लिए पात्र हैं:")
                    for i, scheme in enumerate(schemes[:3], 1):
                        response_parts.append(f"{i}. {scheme['name']}: {scheme['benefits']}")
            
            response = " ".join(response_parts)
            
            # Check if goal is met
            if evaluation.get("goal_met") or current_step.get("next_action") == "completed":
                self.state = AgentState.COMPLETED
                return response
            
            # If asking for info, return and wait for user response
            if current_step.get("next_action") == "ask_info":
                self.state = AgentState.WAITING_INPUT
                return response
            
            # Continue to next iteration
            user_input = ""  # Continue with empty input for next iteration
        
        return "मुझे खेद है, मैं आपकी मदद करने में असमर्थ हूं। कृपया फिर से प्रयास करें।"
    
    def extract_user_info(self, user_input: str):
        """Extract user information from input using pattern matching"""
        import re
        
        # Determine context from last agent message
        history = self.memory.get_recent_history(1)
        last_agent_msg = history[0]['agent'] if history else ""
        
        expecting_income = 'income' in last_agent_msg.lower() or 'आय' in last_agent_msg
        expecting_age = 'age' in last_agent_msg.lower() or 'उम्र' in last_agent_msg
        schemes_shown = "योजनाओं के लिए पात्र हैं" in last_agent_msg or "eligible for" in last_agent_msg
        
        if schemes_shown:
            return # Skip extraction, user is selecting a scheme
        
        # Normalize Indian number system text to digits
        # This prevents "1 lakh" being seen as "1" (Age)
        normalized_input = user_input.lower()
        replacements = {
            'lakh': '00000', 'laakh': '00000', 'lak': '00000', 'लाख': '00000',
            'crore': '0000000', 'cr': '0000000', 'karod': '0000000', 'करोड़': '0000000',
            'thousand': '000', 'hazar': '000', 'k': '000', 'हजार': '000'
        }
        for word, zeros in replacements.items():
            normalized_input = normalized_input.replace(f' {word}', zeros) # Space before
            normalized_input = normalized_input.replace(f'{word} ', zeros) # Space after
            # Also handle attached cases if needed, but space is safer
        
        # Extract age (with or without 'years' keyword)
        age_match = re.search(r'(\d+)', normalized_input)
        if age_match:
            val = int(age_match.group(1))
            
            # If we are expecting INCOME, and the val is small (like 1), DO NOT treat as age
            # unless "year" keyword is explicitly present
            is_explicit_age = 'year' in normalized_input or 'वर्ष' in normalized_input or 'साल' in normalized_input
            
            if expecting_income and not is_explicit_age:
                pass # Ignore digit as age if asking for income
            elif 1 <= val <= 120:
                self.memory.update_user_info('age', val)
        
        # Extract income (with or without currency keyword)
        income_match = re.search(r'(\d+(?:,\d+)?)', normalized_input)
        if income_match:
            income_str = income_match.group(1).replace(',', '')
            income = int(income_str)
            # Only accept if it's a reasonable income (> 100 to avoid small numbers)
            if income > 100:
                self.memory.update_user_info('income', income)
        
        # Extract occupation (Hindi keywords)
        if 'kisan' in user_input.lower() or 'farmer' in user_input.lower() or '\u0915\u093f\u0938\u093e\u0928' in user_input:
            self.memory.update_user_info('occupation', 'किसान')
        
        # Extract location
        loc_input = user_input.lower()
        if 'delhi' in loc_input or '\u0926\u093f\u0932\u094d\u0932\u0940' in user_input:
            self.memory.update_user_info('location', 'delhi')
        elif 'odisha' in loc_input or '\u0913\u0921\u093f\u0936\u093e' in user_input:
            self.memory.update_user_info('location', 'odisha')
        elif 'bharat' in loc_input or 'india' in loc_input or '\u092d\u093e\u0930\u0924' in user_input:
            self.memory.update_user_info('location', 'भारत')
        
        # Extract gender
        if 'woman' in user_input.lower() or 'female' in user_input.lower() or '\u092e\u0939\u093f\u0932\u093e' in user_input:
            self.memory.update_user_info('gender', 'महिला')
        elif 'man' in user_input.lower() or 'male' in user_input.lower() or '\u092a\u0941\u0930\u0941\u0937' in user_input:
            self.memory.update_user_info('gender', 'पुरुष')
