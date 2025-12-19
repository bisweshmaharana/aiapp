# Tool Invocation Flow

## Overview

The tool system allows the agent to execute actions beyond conversation, specifically checking eligibility and retrieving scheme information.

## Tool Architecture

```mermaid
graph TB
    Agent[Agent Core] --> Registry[Tool Registry]
    Registry --> Eligibility[Eligibility Engine]
    Registry --> SchemeInfo[Scheme Info]
    Eligibility --> DB[(Schemes Database)]
    SchemeInfo --> DB
    
    style Registry fill:#bfb,stroke:#333,stroke-width:3px
```

## Available Tools

### Tool 1: Eligibility Engine

**Name**: `check_eligibility`

**Description**: ବ୍ୟବହାରକାରୀଙ୍କ ସୂଚନା ଆଧାରରେ ଯୋଗ୍ୟ ଯୋଜନା ଖୋଜନ୍ତୁ (Check user eligibility for schemes)

**Input Parameters**:
```python
{
    "user_info": {
        "age": int,
        "income": int,
        "gender": str,
        "occupation": str,
        "location": str,
        "caste": str,
        "land_ownership": bool,
        "land_acres": float,
        "student": bool,
        "pregnant": bool,
        "bpl_card": bool
    }
}
```

**Output**:
```python
[
    {
        "id": "PM_KISAN",
        "name": "ପ୍ରଧାନମନ୍ତ୍ରୀ କିସାନ ସମ୍ମାନ ନିଧି",
        "name_en": "PM-KISAN",
        "description": "କୃଷକମାନଙ୍କୁ ବାର୍ଷିକ ଆର୍ଥିକ ସହାୟତା",
        "benefits": "ବର୍ଷକୁ ₹6000 ତିନି କିସ୍ତିରେ",
        "application_steps": [...]
    }
]
```

**Eligibility Logic**:

```mermaid
graph TD
    Start[User Info] --> CheckAge{Age Match?}
    CheckAge -->|No| Reject[Not Eligible]
    CheckAge -->|Yes| CheckIncome{Income Match?}
    CheckIncome -->|No| Reject
    CheckIncome -->|Yes| CheckOccupation{Occupation Match?}
    CheckOccupation -->|No| Reject
    CheckOccupation -->|Yes| CheckGender{Gender Match?}
    CheckGender -->|No| Reject
    CheckGender -->|Yes| CheckCaste{Caste Match?}
    CheckCaste -->|No| Reject
    CheckCaste -->|Yes| CheckState{State Match?}
    CheckState -->|No| Reject
    CheckState -->|Yes| Eligible[Eligible]
```

**Example**:
```python
# User: 65 years old, income 20000, farmer, Odisha
result = check_eligibility({
    "age": 65,
    "income": 20000,
    "occupation": "କୃଷକ",
    "location": "ଓଡ଼ିଶା"
})

# Returns: [Madhu Babu Pension, KALIA Yojana]
```

### Tool 2: Scheme Information

**Name**: `get_scheme_details`

**Description**: ଯୋଜନା ID ଦ୍ୱାରା ବିସ୍ତୃତ ସୂଚନା ପାଆନ୍ତୁ (Get detailed scheme information)

**Input**:
```python
{
    "scheme_id": "PM_KISAN"
}
```

**Output**:
```python
{
    "id": "PM_KISAN",
    "name": "ପ୍ରଧାନମନ୍ତ୍ରୀ କିସାନ ସମ୍ମାନ ନିଧି",
    "description": "କୃଷକମାନଙ୍କୁ ବାର୍ଷିକ ଆର୍ଥିକ ସହାୟତା",
    "benefits": "ବର୍ଷକୁ ₹6000 ତିନି କିସ୍ତିରେ",
    "eligibility": {...},
    "application_steps": [
        "ନିକଟସ୍ଥ CSC କେନ୍ଦ୍ରକୁ ଯାଆନ୍ତୁ",
        "ଆଧାର କାର୍ଡ ଏବଂ ଜମି ଦଲିଲ ନେଇ ଯାଆନ୍ତୁ",
        ...
    ]
}
```

### Tool 3: Application Steps

**Name**: `get_application_steps`

**Description**: ଯୋଜନା ପାଇଁ ଆବେଦନ ପଦକ୍ଷେପ ପାଆନ୍ତୁ (Get application steps)

**Input**:
```python
{
    "scheme_id": "KALIA_YOJANA"
}
```

**Output**:
```python
[
    "kalia.odisha.gov.in ୱେବସାଇଟ୍ ପରିଦର୍ଶନ କରନ୍ତୁ",
    "ଅନଲାଇନ୍ ଆବେଦନ ପୂରଣ କରନ୍ତୁ",
    "ଜମି ଦଲିଲ ଅପଲୋଡ୍ କରନ୍ତୁ",
    "ବ୍ୟାଙ୍କ ବିବରଣୀ ପ୍ରଦାନ କରନ୍ତୁ"
]
```

### Tool 4: Search Schemes

**Name**: `search_schemes`

**Description**: କୀୱାର୍ଡ ଦ୍ୱାରା ଯୋଜନା ଖୋଜନ୍ତୁ (Search schemes by keyword)

**Input**:
```python
{
    "keyword": "ସ୍ୱାସ୍ଥ୍ୟ"  # Health
}
```

**Output**:
```python
[
    {
        "id": "BIJU_SWASTHYA_KALYAN",
        "name": "ବିଜୁ ସ୍ୱାସ୍ଥ୍ୟ କଲ୍ୟାଣ ଯୋଜନା",
        ...
    },
    {
        "id": "BSKY_HEALTH",
        "name": "ବିଜୁ ସ୍ୱାସ୍ଥ୍ୟ କଲ୍ୟାଣ ଯୋଜନା (BSKY)",
        ...
    }
]
```

## Invocation Flow

```mermaid
sequenceDiagram
    participant A as Agent
    participant P as Planner
    participant E as Executor
    participant R as Registry
    participant T as Tool
    participant D as Database
    
    A->>P: User input + context
    P->>P: Determine tool needed
    P-->>A: Plan with tool_name
    A->>E: Execute plan
    E->>R: execute_tool(name, params)
    R->>R: Validate tool exists
    R->>T: Call tool function
    T->>D: Query data
    D-->>T: Return data
    T->>T: Apply logic
    T-->>R: Return result
    R-->>E: Return result
    E-->>A: Execution result
    A->>A: Evaluate result
```

## Tool Registration

Tools are registered at system startup:

```python
class ToolRegistry:
    def __init__(self):
        self.tools = {}
        self._register_tools()
    
    def _register_tools(self):
        # Initialize tool instances
        eligibility = EligibilityEngine(schemes_file)
        scheme_info = SchemeInfo(schemes_file)
        
        # Register tools
        self.register_tool(
            name="check_eligibility",
            function=eligibility.check_eligibility,
            description="..."
        )
```

## Tool Execution

```python
def execute_tool(tool_name, **kwargs):
    # Validate tool exists
    if tool_name not in self.tools:
        return {"error": "Tool not found"}
    
    # Execute with error handling
    try:
        result = self.tools[tool_name](**kwargs)
        return result
    except Exception as e:
        return {"error": str(e)}
```

## Error Handling

### 1. Tool Not Found

**Scenario**: Agent requests non-existent tool

**Handling**:
```python
{
    "error": "Tool 'invalid_tool' not found"
}
```

**Agent Response**: Replan with available tools

### 2. Missing Parameters

**Scenario**: Required parameter not provided

**Handling**:
```python
{
    "error": "Missing required parameter: user_info"
}
```

**Agent Response**: Ask user for missing information

### 3. Invalid Parameters

**Scenario**: Parameter has wrong type/format

**Handling**:
```python
{
    "error": "Invalid parameter: age must be integer"
}
```

**Agent Response**: Request clarification from user

### 4. No Results

**Scenario**: No schemes match criteria

**Handling**:
```python
[]  # Empty list
```

**Agent Response**: Inform user no schemes found, suggest alternatives

## Tool Selection Logic

The agent uses LLM to decide which tool to use:

```python
# LLM analyzes user input and context
if missing_user_info:
    tool = None  # Ask for info first
elif have_sufficient_info:
    tool = "check_eligibility"
elif user_asks_about_specific_scheme:
    tool = "get_scheme_details"
elif user_asks_how_to_apply:
    tool = "get_application_steps"
```

## Tool Chaining

Multiple tools can be used in sequence:

```mermaid
graph LR
    A[check_eligibility] --> B[get_scheme_details]
    B --> C[get_application_steps]
```

**Example**:
1. Check eligibility → Find 3 schemes
2. Get details for top scheme
3. Get application steps

## Performance Considerations

**Current Implementation**:
- Tools execute synchronously
- No caching
- File-based database

**Production Optimizations**:
1. Implement caching for frequently accessed schemes
2. Use database with indexes
3. Async tool execution
4. Batch operations when possible
5. Connection pooling

## Testing Tools

**Test Cases**:

1. **Eligibility Engine**:
   - User matches all criteria → Returns schemes
   - User matches no criteria → Returns empty
   - User matches some criteria → Returns partial matches

2. **Scheme Info**:
   - Valid scheme ID → Returns details
   - Invalid scheme ID → Returns None
   - Missing scheme ID → Returns error

3. **Application Steps**:
   - Valid scheme → Returns steps
   - Invalid scheme → Returns None

4. **Search**:
   - Keyword matches → Returns results
   - No matches → Returns empty
   - Odia keyword → Returns results
   - English keyword → Returns results

## Adding New Tools

To add a new tool:

1. Create tool class in `tools/` directory
2. Implement tool logic
3. Register in `ToolRegistry._register_tools()`
4. Add description in Odia
5. Update documentation

**Example**:
```python
# tools/document_checker.py
class DocumentChecker:
    def check_documents(self, scheme_id, user_docs):
        # Logic to verify required documents
        return {"missing": [...], "valid": [...]}

# Register
registry.register_tool(
    name="check_documents",
    function=checker.check_documents,
    description="ଆବଶ୍ୟକ ଦଲିଲ ଯାଞ୍ଚ କରନ୍ତୁ"
)
```
