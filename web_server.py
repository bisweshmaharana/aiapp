"""
Flask Web Server for Hindi Voice Agent
Provides REST API for web interface
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agent_core import AgentCore
from memory_manager import MemoryManager
from tools.tool_registry import ToolRegistry

app = Flask(__name__, static_folder='web')
CORS(app)

# Initialize agent components
memory = MemoryManager()
tools = ToolRegistry()
agent = AgentCore(memory, tools)

@app.route('/')
def index():
    return send_from_directory('web', 'index.html')

@app.route('/process', methods=['POST'])
def process():
    try:
        data = request.json
        user_input = data.get('input', '')
        
        if not user_input:
            return jsonify({'error': 'No input provided'}), 400
        
        # Extract user information
        agent.extract_user_info(user_input)
        
        # Process through agent
        response = agent.process_user_input(user_input)
        
        # Save conversation
        memory.add_turn(user_input, response)
        
        return jsonify({
            'response': response,
            'user_info': memory.get_user_info()
        })
        
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({
            'response': f"System Error: {str(e)}",
            'user_info': {}
        })

@app.route('/reset', methods=['POST'])
def reset():
    try:
        memory.reset()
        return jsonify({'message': 'Memory reset successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("=" * 60)
    print("Starting Hindi Voice Agent Web Server")
    print("=" * 60)
    print("\nOpen your browser and go to:")
    print("http://localhost:5000")
    print("\nPress Ctrl+C to stop the server\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
