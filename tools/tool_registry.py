"""
Tool Registry
Manages tool registration and execution
"""

from typing import Dict, Any, Callable, List
import config
from tools.eligibility_engine import EligibilityEngine
from tools.scheme_info import SchemeInfo


class ToolRegistry:
    def __init__(self):
        self.tools: Dict[str, Callable] = {}
        self.tool_descriptions: Dict[str, str] = {}
        self._register_tools()
    
    def _register_tools(self):
        """Register all available tools"""
        
        # Initialize tool instances
        eligibility_engine = EligibilityEngine(config.SCHEMES_DATA_FILE)
        scheme_info = SchemeInfo(config.SCHEMES_DATA_FILE)
        
        # Register eligibility engine
        self.register_tool(
            name="check_eligibility",
            function=eligibility_engine.check_eligibility,
            description="उपयोगकर्ता की जानकारी के आधार पर पात्र योजनाएं खोजें। आवश्यक: आयु, आय, लिंग, जाति, पेशा, स्थान। (Check user eligibility for schemes based on age, income, gender, caste, occupation, location)"
        )
        
        # Register scheme info retrieval
        self.register_tool(
            name="get_scheme_details",
            function=scheme_info.get_scheme_details,
            description="योजना ID द्वारा विस्तृत जानकारी प्राप्त करें। (Get detailed scheme information by ID)"
        )
        
        self.register_tool(
            name="get_application_steps",
            function=scheme_info.get_application_steps,
            description="योजना के लिए आवेदन के चरण प्राप्त करें। (Get application steps for a scheme)"
        )
        
        self.register_tool(
            name="search_schemes",
            function=scheme_info.search_schemes,
            description="कीवर्ड द्वारा योजनाएं खोजें। (Search schemes by keyword)"
        )
    
    def register_tool(self, name: str, function: Callable, description: str):
        """Register a new tool"""
        self.tools[name] = function
        self.tool_descriptions[name] = description
    
    def execute_tool(self, tool_name: str, **kwargs) -> Any:
        """
        Execute a tool with given parameters
        
        Args:
            tool_name: Name of the tool to execute
            **kwargs: Tool parameters
        
        Returns:
            Tool execution result
        """
        if tool_name not in self.tools:
            return {"error": f"Tool '{tool_name}' not found"}
        
        try:
            result = self.tools[tool_name](**kwargs)
            return result
        except Exception as e:
            return {"error": f"Tool execution failed: {str(e)}"}
    
    def get_available_tools(self) -> List[Dict[str, str]]:
        """Get list of available tools with descriptions"""
        return [
            {"name": name, "description": desc}
            for name, desc in self.tool_descriptions.items()
        ]
    
    def get_tool_description(self, tool_name: str) -> str:
        """Get description of a specific tool"""
        return self.tool_descriptions.get(tool_name, "")
