# Memory Handling

## Overview

The Memory Manager is responsible for maintaining conversation state, persisting user information, and detecting contradictions in user input.

## Architecture

```mermaid
graph TB
    Agent[Agent Core] --> Memory[Memory Manager]
    Memory --> History[Conversation History]
    Memory --> UserInfo[User Information]
    Memory --> Contradictions[Contradiction Tracker]
    Memory --> File[conversation_memory.json]
    
    style Memory fill:#fbb,stroke:#333,stroke-width:3px
```

## Components

### 1. Conversation History

**Purpose**: Track all conversation turns

**Structure**:
```json
{
  "history": [
    {
      "timestamp": "2025-12-20T00:00:00",
      "user": "User input in Odia",
      "agent": "Agent response in Odia",
      "metadata": {
        "state": "planning",
        "tools_used": ["check_eligibility"]
      }
    }
  ]
}
```

**Features**:
- Stores last 20 turns (configurable)
- Includes timestamps
- Preserves metadata for debugging
- Persisted to disk

### 2. User Information

**Purpose**: Store extracted user details

**Tracked Fields**:
```python
user_info = {
    "age": int,
    "income": int,
    "gender": str,  # "ମହିଳା", "ପୁରୁଷ", "ଅନ୍ୟ"
    "occupation": str,  # in Odia
    "location": str,  # in Odia
    "caste": str,  # "SC", "ST", "OBC", "General"
    "land_ownership": bool,
    "land_acres": float,
    "student": bool,
    "pregnant": bool,
    "bpl_card": bool
}
```

**Update Logic**:
```python
def update_user_info(key, value):
    if key exists and value != old_value:
        # Contradiction detected
        record_contradiction(key, old_value, value)
    
    user_info[key] = value
    save_to_disk()
```

### 3. Contradiction Detection

**Purpose**: Identify when user provides conflicting information

**Detection Logic**:

When user updates existing information:
```python
old_income = 50000
new_income = 100000

contradiction = {
    "field": "income",
    "old_value": 50000,
    "new_value": 100000,
    "timestamp": "2025-12-20T00:05:00"
}
```

**Handling Strategy**:

1. **Detect**: Compare new value with stored value
2. **Record**: Add to contradictions list
3. **Notify Agent**: Return contradiction to agent
4. **Clarify**: Agent asks user which value is correct
5. **Resolve**: Update with confirmed value
6. **Clear**: Remove from contradictions list

**Example Flow**:

```mermaid
sequenceDiagram
    participant U as User
    participant A as Agent
    participant M as Memory
    
    U->>A: "ମୋର ଆୟ 50000"
    A->>M: update_user_info("income", 50000)
    M-->>A: OK
    
    Note over U,M: Later in conversation...
    
    U->>A: "ମୋର ଆୟ 100000"
    A->>M: update_user_info("income", 100000)
    M-->>A: Contradiction detected!
    A->>U: "ଆପଣ ପୂର୍ବରୁ 50000 କହିଥିଲେ, ବର୍ତ୍ତମାନ 100000 କହୁଛନ୍ତି। କେଉଁଟି ସଠିକ୍?"
    U->>A: "100000 ସଠିକ୍"
    A->>M: clear_contradictions()
    M-->>A: OK
```

## Persistence

### File Format

**Location**: `conversation_memory.json` (configurable)

**Structure**:
```json
{
  "history": [...],
  "user_info": {...},
  "contradictions": [...],
  "last_updated": "2025-12-20T00:10:00"
}
```

### Save/Load Operations

**Save**:
- Triggered after every update
- Atomic write to prevent corruption
- UTF-8 encoding for Odia text

**Load**:
- On system startup
- Graceful handling of missing/corrupt files
- Creates new file if not exists

## Context Summarization

The memory manager provides context summaries to the agent:

```python
def get_context_summary():
    summary = []
    
    if user_info:
        summary.append(f"User Info: {format_user_info()}")
    
    if contradictions:
        summary.append(f"Contradictions: {len(contradictions)}")
    
    if conversation_history:
        summary.append(f"Turns: {len(conversation_history)}")
    
    return " | ".join(summary)
```

**Example Output**:
```
User Info: age=65, income=20000, occupation=କୃଷକ | Turns: 5
```

## Information Extraction

The agent extracts information from user speech using LLM:

```python
# User says: "ମୋର ବୟସ 65 ଏବଂ ମୁଁ ଜଣେ କୃଷକ"

extracted = {
    "age": 65,
    "occupation": "କୃଷକ"
}

for key, value in extracted.items():
    memory.update_user_info(key, value)
```

## Memory Lifecycle

```mermaid
stateDiagram-v2
    [*] --> Empty: System Start
    Empty --> Populated: User Provides Info
    Populated --> Updated: New Info
    Updated --> Contradiction: Conflicting Info
    Contradiction --> Resolved: User Clarifies
    Resolved --> Populated
    Populated --> Persisted: Save to Disk
    Persisted --> Loaded: System Restart
    Loaded --> Populated
```

## Edge Cases

### 1. Missing File

**Scenario**: First run or file deleted

**Handling**:
```python
if not file_exists:
    create_empty_memory()
    initialize_defaults()
```

### 2. Corrupt File

**Scenario**: Invalid JSON

**Handling**:
```python
try:
    load_from_file()
except JSONDecodeError:
    backup_corrupt_file()
    create_empty_memory()
```

### 3. Multiple Contradictions

**Scenario**: User changes multiple fields

**Handling**:
- Detect all contradictions
- Ask about most critical first (e.g., income before occupation)
- Resolve one at a time

### 4. Partial Information

**Scenario**: User provides some but not all required fields

**Handling**:
- Store what is provided
- Track missing fields
- Agent asks for missing information

## Privacy Considerations

For production deployment:

1. **Encryption**: Encrypt memory file at rest
2. **Retention**: Implement automatic deletion after N days
3. **User Control**: Allow users to view/delete their data
4. **Anonymization**: Remove PII when not needed
5. **Access Control**: Restrict file permissions

## Performance Optimization

Current implementation is optimized for single-user demo:

For production:
1. Use database instead of JSON file
2. Implement caching layer
3. Index frequently accessed fields
4. Batch write operations
5. Async I/O for file operations

## Testing Memory

**Test Scenarios**:

1. **Basic Storage**:
   - Store user info
   - Verify persistence
   - Load and verify

2. **Contradiction Detection**:
   - Provide conflicting info
   - Verify detection
   - Verify resolution

3. **History Management**:
   - Add 25 turns
   - Verify only last 20 kept
   - Verify oldest removed

4. **File Operations**:
   - Test save/load cycle
   - Test corrupt file handling
   - Test missing file handling
