# Agent Lifecycle

## Overview

The agent implements a **Planner → Executor → Evaluator** loop, which is a true agentic pattern that allows autonomous decision-making and self-correction.

## Lifecycle States

```mermaid
stateDiagram-v2
    [*] --> IDLE
    IDLE --> PLANNING: User Input
    PLANNING --> EXECUTING: Plan Created
    EXECUTING --> EVALUATING: Action Executed
    EVALUATING --> PLANNING: Goal Not Met
    EVALUATING --> WAITING_INPUT: Need User Info
    EVALUATING --> COMPLETED: Goal Met
    WAITING_INPUT --> PLANNING: User Response
    COMPLETED --> [*]
    EVALUATING --> FAILED: Max Iterations
    FAILED --> [*]
```

## Phase Details

### 1. IDLE State

**Entry Condition**: System startup or conversation completion

**Activities**:
- Wait for user input
- Display welcome message
- Initialize components

**Exit Condition**: User speaks

### 2. PLANNING Phase

**Purpose**: Analyze user input and decide next action

**Process**:
1. Retrieve context from memory (user info, history, contradictions)
2. Build planning prompt with context
3. Call LLM to generate action plan
4. Parse LLM response into structured plan

**LLM Prompt Structure**:
```
System: You are a government scheme assistant...
Available tools: [tool descriptions]
Respond in JSON format with plan

User: [user input]
Context: [user info, contradictions]
```

**Plan Output**:
```json
{
  "analysis": "Analysis in Odia",
  "missing_info": ["list of missing fields"],
  "next_action": "ask_info|check_eligibility|provide_details|completed",
  "tool_to_use": "tool_name or null",
  "tool_params": {},
  "response_to_user": "Response in Odia"
}
```

**Decision Logic**:
- If contradictions detected → Ask for clarification
- If missing critical info → Ask user
- If sufficient info → Use eligibility tool
- If schemes found → Provide details

**Exit Condition**: Plan created

### 3. EXECUTING Phase

**Purpose**: Execute the planned action

**Process**:
1. Extract current step from plan
2. If no tool needed → Return response directly
3. If tool needed → Execute tool with parameters
4. Store execution result

**Tool Execution**:
```python
result = tools.execute_tool(
    tool_name="check_eligibility",
    user_info={...}
)
```

**Error Handling**:
- Tool not found → Return error response
- Tool execution fails → Retry or ask for clarification
- Invalid parameters → Request missing information

**Exit Condition**: Action executed (success or failure)

### 4. EVALUATING Phase

**Purpose**: Validate execution results and determine next steps

**Process**:
1. Analyze execution result
2. Call LLM to evaluate if goal is met
3. Determine next action
4. Format response for user

**Evaluation Prompt**:
```
System: Evaluate if goal is met
Respond in JSON format

Execution result: [result]
User info: [current user info]
```

**Evaluation Output**:
```json
{
  "goal_met": true/false,
  "evaluation": "Evaluation in Odia",
  "next_step": "continue|completed|ask_clarification|retry",
  "response_to_user": "Response in Odia"
}
```

**Decision Logic**:
- Goal met → Transition to COMPLETED
- Need more info → Transition to WAITING_INPUT
- Need to retry → Transition back to PLANNING
- Max iterations reached → Transition to FAILED

**Exit Condition**: Evaluation complete

### 5. WAITING_INPUT State

**Purpose**: Wait for user to provide requested information

**Activities**:
- Present question to user
- Listen for response
- Extract information from response
- Update memory

**Information Extraction**:
The agent uses LLM to extract structured information:
```python
agent.extract_user_info(user_input)
# Updates memory with: age, income, gender, occupation, etc.
```

**Exit Condition**: User provides input

### 6. COMPLETED State

**Purpose**: Conversation goal achieved

**Activities**:
- Present final results
- Save conversation to memory
- Reset agent state

**Exit Condition**: User starts new conversation or exits

### 7. FAILED State

**Purpose**: Unable to help user after max iterations

**Activities**:
- Apologize to user
- Suggest trying again
- Log failure reason

**Exit Condition**: User starts new conversation or exits

## Iteration Control

To prevent infinite loops:

```python
MAX_ITERATIONS = 10
iteration_count = 0

while iteration_count < MAX_ITERATIONS:
    plan → execute → evaluate
    
    if goal_met or waiting_for_input:
        break
    
    iteration_count += 1
```

## Self-Correction Mechanisms

### 1. Contradiction Detection

When user provides conflicting information:

```python
old_value = memory.user_info["income"]
new_value = extracted_income

if old_value != new_value:
    # Detected contradiction
    ask_clarification()
```

### 2. Missing Information Recovery

When tool execution fails due to missing data:

```python
if "error" in result:
    # Identify missing fields
    # Ask user for specific information
    # Retry after receiving response
```

### 3. Evaluation-Based Retry

If evaluation determines result is insufficient:

```python
if not evaluation["goal_met"]:
    # Return to planning with updated context
    # Try different approach
```

## Example Lifecycle Flow

**Scenario**: User wants to find eligible schemes

```mermaid
sequenceDiagram
    participant U as User
    participant A as Agent
    
    Note over A: IDLE
    U->>A: "ମୁଁ ଯୋଜନା ଖୋଜୁଛି"
    Note over A: PLANNING
    A->>A: Analyze: Need user info
    Note over A: EXECUTING
    A->>U: "ଆପଣଙ୍କର ବୟସ କେତେ?"
    Note over A: WAITING_INPUT
    U->>A: "ମୋର ବୟସ 65"
    Note over A: PLANNING
    A->>A: Extract age=65, still need income
    Note over A: EXECUTING
    A->>U: "ଆପଣଙ୍କର ବାର୍ଷିକ ଆୟ?"
    Note over A: WAITING_INPUT
    U->>A: "20000 ଟଙ୍କା"
    Note over A: PLANNING
    A->>A: Have age, income. Check eligibility
    Note over A: EXECUTING
    A->>A: Execute eligibility_tool
    Note over A: EVALUATING
    A->>A: Found 2 schemes, goal met
    Note over A: COMPLETED
    A->>U: "ଆପଣ 2ଟି ଯୋଜନା ପାଇଁ ଯୋଗ୍ୟ..."
```

## Key Design Principles

1. **Autonomy**: Agent decides next steps without hardcoded flows
2. **Self-Correction**: Evaluator can trigger replanning
3. **Context Awareness**: Memory provides persistent context
4. **Graceful Degradation**: Fallback responses when LLM fails
5. **User-Centric**: Always prioritize clear communication with user
