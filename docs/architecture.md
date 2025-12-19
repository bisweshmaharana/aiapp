# System Architecture

## Overview

The Odia Voice Agent is a voice-first agentic AI system that helps users identify and apply for government welfare schemes. The system operates entirely in Odia language and implements a true agentic workflow.

## High-Level Architecture

```mermaid
graph TB
    User[User Voice Input] --> STT[STT Module<br/>Whisper]
    STT --> Agent[Agent Core<br/>Planner-Executor-Evaluator]
    Agent --> Memory[Memory Manager]
    Agent --> Tools[Tool Registry]
    Tools --> Eligibility[Eligibility Engine]
    Tools --> SchemeInfo[Scheme Information]
    Eligibility --> Data[Schemes Database]
    SchemeInfo --> Data
    Agent --> LLM[Local LLM<br/>Ollama/Llama3.2]
    Agent --> TTS[TTS Module<br/>gTTS]
    TTS --> Output[Voice Output]
    
    style Agent fill:#f9f,stroke:#333,stroke-width:4px
    style STT fill:#bbf,stroke:#333,stroke-width:2px
    style TTS fill:#bbf,stroke:#333,stroke-width:2px
    style Tools fill:#bfb,stroke:#333,stroke-width:2px
    style Memory fill:#fbb,stroke:#333,stroke-width:2px
```

## Component Details

### 1. STT Module (Speech-to-Text)

**Technology**: OpenAI Whisper (small model)

**Responsibilities**:
- Capture audio from microphone
- Voice activity detection (VAD)
- Transcribe Odia speech to text
- Handle silence and noise

**Key Features**:
- Automatic silence detection
- Configurable recording duration
- Support for continuous listening

### 2. TTS Module (Text-to-Speech)

**Technology**: Google Text-to-Speech (gTTS)

**Responsibilities**:
- Convert Odia text to speech
- Play audio output
- Manage audio playback

**Key Features**:
- Natural Odia voice synthesis
- Volume control
- Temporary file management

### 3. Agent Core

**Technology**: Custom implementation with local LLM (Ollama/Llama3.2)

**Responsibilities**:
- Implement Planner-Executor-Evaluator loop
- Manage conversation flow
- Make autonomous decisions
- Extract user information
- Handle failures and edge cases

**Architecture Pattern**: Agentic Loop

```mermaid
graph LR
    Plan[Planner<br/>Analyze & Plan] --> Execute[Executor<br/>Execute Actions]
    Execute --> Evaluate[Evaluator<br/>Validate Results]
    Evaluate --> |Goal Not Met| Plan
    Evaluate --> |Goal Met| Complete[Completed]
```

### 4. Memory Manager

**Technology**: JSON-based persistence

**Responsibilities**:
- Store conversation history
- Maintain user information
- Detect contradictions
- Provide context to agent

**Key Features**:
- Persistent storage across sessions
- Contradiction detection and resolution
- Context summarization
- History management

### 5. Tool Registry

**Responsibilities**:
- Register available tools
- Execute tool calls
- Handle tool errors
- Provide tool descriptions

**Available Tools**:

#### Tool 1: Eligibility Engine
- **Input**: User information (age, income, gender, occupation, location, etc.)
- **Output**: List of eligible schemes
- **Logic**: Match user criteria against scheme eligibility rules

#### Tool 2: Scheme Information
- **Input**: Scheme ID or search keyword
- **Output**: Detailed scheme information, benefits, application steps
- **Logic**: Retrieve from mock database

### 6. Data Layer

**Technology**: JSON file storage

**Contents**:
- 8 government schemes with Odia translations
- Eligibility criteria for each scheme
- Benefits information
- Application procedures

## Technology Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| STT | OpenAI Whisper | Odia speech recognition |
| TTS | gTTS | Odia speech synthesis |
| LLM | Ollama (Llama3.2:3b) | Reasoning and planning |
| Audio I/O | sounddevice, pygame | Microphone input, speaker output |
| Data Storage | JSON | Schemes database, memory |
| Language | Python 3.8+ | Implementation |

## Data Flow

```mermaid
sequenceDiagram
    participant U as User
    participant S as STT
    participant A as Agent
    participant M as Memory
    participant T as Tools
    participant L as LLM
    participant V as TTS
    
    U->>S: Speak in Odia
    S->>A: Transcribed text
    A->>M: Get context
    M-->>A: User info, history
    A->>L: Plan next action
    L-->>A: Action plan
    A->>A: Extract user info
    A->>M: Update user info
    M-->>A: Contradiction check
    A->>T: Execute tool
    T-->>A: Tool result
    A->>L: Evaluate result
    L-->>A: Evaluation
    A->>V: Generate response
    V->>U: Speak in Odia
```

## State Management

The agent maintains state through:

1. **Agent State**: Current phase (IDLE, PLANNING, EXECUTING, EVALUATING, WAITING_INPUT, COMPLETED, FAILED)
2. **Memory State**: User information, conversation history, contradictions
3. **Execution State**: Current plan, execution results, iteration count

## Failure Handling

The system handles failures at multiple levels:

1. **STT Failures**:
   - No audio detected → Ask user to repeat
   - Transcription error → Retry with error message

2. **LLM Failures**:
   - Connection error → Fallback to predefined responses
   - Invalid JSON → Use default plan structure

3. **Tool Failures**:
   - Missing data → Ask for required information
   - Invalid parameters → Request clarification

4. **Conversation Failures**:
   - Contradictory information → Detect and ask for clarification
   - Missing information → Ask targeted questions
   - Max iterations reached → Graceful exit with apology

## Scalability Considerations

Current implementation is designed for demonstration. For production:

1. Replace JSON storage with proper database
2. Add authentication and user management
3. Integrate real government scheme APIs
4. Implement proper error tracking and monitoring
5. Add multi-user support
6. Optimize LLM prompts for better performance
7. Add caching layer for frequently accessed data
