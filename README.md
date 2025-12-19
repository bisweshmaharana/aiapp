# Odia Government Scheme Voice Assistant

Voice-first agentic AI system that helps users identify and apply for government welfare schemes in Odia language.

## Features

- **Voice-First Interaction**: Complete voice input/output in Odia
- **Agentic Decision Making**: Planner → Executor → Evaluator loop
- **Tool Usage**: Eligibility checking and scheme information retrieval
- **Conversation Memory**: Persistent user information with contradiction detection
- **Failure Handling**: Graceful recovery from errors and unclear input

## Architecture

The system implements a true agentic workflow:

1. **Planner**: Analyzes user input using rule-based reasoning and creates action plan
2. **Executor**: Executes planned actions using tools
3. **Evaluator**: Validates results and determines next steps

## Prerequisites

- Python 3.8 or higher
- Microphone for voice input
- Speakers for voice output

## Installation

### Install Python Dependencies

```bash
pip install -r requirements.txt
```

## Project Structure

```
odia_agent/
├── main.py                 # Entry point
├── config.py              # Configuration
├── agent_core.py          # Planner-Executor-Evaluator loop
├── stt_module.py          # Speech-to-text (Whisper)
├── tts_module.py          # Text-to-speech (gTTS)
├── memory_manager.py      # Conversation memory
├── tools/
│   ├── __init__.py
│   ├── eligibility_engine.py   # Eligibility checking tool
│   ├── scheme_info.py          # Scheme information tool
│   └── tool_registry.py        # Tool management
├── data/
│   └── schemes.json       # Mock government schemes database
├── docs/                  # Documentation
├── demo/                  # Demo scripts and examples
├── evaluation/            # Evaluation transcripts
└── requirements.txt       # Python dependencies
```

## Usage

### Start the Agent

```bash
python main.py
```

### Interaction Flow

1. System greets you in Odia
2. Speak your request in Odia (e.g., "ମୁଁ ସରକାରୀ ଯୋଜନା ପାଇଁ ଆବେଦନ କରିବାକୁ ଚାହୁଁଛି")
3. Agent asks for required information (age, income, occupation, etc.)
4. Provide information when prompted
5. Agent identifies eligible schemes and provides details
6. Agent explains application steps

### Exit

Say "ବନ୍ଦ କର" (stop) or press Ctrl+C

## Available Government Schemes

The system includes 8 mock government schemes:

1. PM-KISAN (ପ୍ରଧାନମନ୍ତ୍ରୀ କିସାନ ସମ୍ମାନ ନିଧି)
2. Biju Swasthya Kalyan Yojana (ବିଜୁ ସ୍ୱାସ୍ଥ୍ୟ କଲ୍ୟାଣ ଯୋଜନା)
3. Madhu Babu Pension Yojana (ମଧୁ ବାବୁ ପେନସନ ଯୋଜନା)
4. KALIA Yojana (କାଳିଆ ଯୋଜନା)
5. BSKY Health Insurance
6. SC/ST Scholarship (SC/ST ଛାତ୍ରବୃତ୍ତି)
7. Ujjwala Yojana (ଉଜ୍ଜ୍ୱଳା ଯୋଜନା)
8. Mamata Yojana (ମାମତା ଯୋଜନା)

## Configuration

Edit `config.py` to customize:

- STT/TTS parameters
- LLM model and settings
- Audio configuration
- Debug settings

## Troubleshooting

### Whisper Model Issues

If Whisper fails to load:
```bash
pip install --upgrade openai-whisper
```

### Audio Issues

Test microphone:
```python
import sounddevice as sd
print(sd.query_devices())
```

### gTTS Language Support

gTTS supports Odia (language code: 'or'). If issues occur, check internet connection as gTTS requires online access.

## Logging

Debug logs are saved to `agent.log` in the project directory.

## Documentation

See the `docs/` directory for:
- Architecture diagrams
- Agent lifecycle explanation
- Memory handling details
- Tool invocation flow

## Demo

See the `demo/` directory for:
- Scripted demo flow
- Example interactions
- Edge cases

## Evaluation

See the `evaluation/` directory for conversation transcripts demonstrating:
- Successful scheme identification
- Failure handling
- Contradiction recovery

## License

This is a demonstration project for educational purposes.
