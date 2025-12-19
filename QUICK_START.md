# Quick Start Guide

## Installation Issue? Use Text Demo Mode!

If you're having trouble installing Whisper (common on Python 3.14), use the text-based demo instead:

### Option 1: Text Demo (Recommended for Testing)

```bash
cd "d:\Antigravity Projects\AiAPP\odia_agent"
python demo_text.py
```

This runs the **complete agentic system** (Planner-Executor-Evaluator) with text input/output instead of voice.

### Test the System

Once running, try this conversation:

```
You: I want government scheme
Agent: ଆପଣଙ୍କର ବୟସ କେତେ? (What is your age?)

You: 68 ବର୍ଷ
Agent: ଆପଣଙ୍କର ବାର୍ଷିକ ଆୟ କେତେ? (What is your annual income?)

You: 18000 ଟଙ୍କା
Agent: ଆପଣଙ୍କର ବୃତ୍ତି କ'ଣ ଏବଂ ଆପଣ କେଉଁଠାରେ ରୁହନ୍ତି?

You: ଓଡ଼ିଶା
Agent: [Shows eligible schemes - Madhu Babu Pension]
```

### Option 2: Full Voice Mode (If you can install Whisper)

For Windows with Python 3.14, Whisper installation may fail. If you want to try anyway:

```bash
# Try installing from git
pip install git+https://github.com/openai/whisper.git

# Then run
python main.py
```

---

## What Works in Text Demo

✅ **Complete Agentic System**:
- Planner (rule-based reasoning)
- Executor (tool invocation)
- Evaluator (goal assessment)

✅ **All Features**:
- Memory management
- Contradiction detection
- Tool usage (Eligibility Engine + Scheme Info)
- 8 government schemes in Odia

✅ **Test Scenarios**:
- Success: Find eligible schemes
- Failure: Handle missing info
- Edge case: Detect contradictions

---

## System Architecture

The text demo runs the **exact same agent logic** as the voice version, just without STT/TTS:

```
User Text Input → Agent Core (Planner-Executor-Evaluator) → Text Output
                        ↓
                  Memory + Tools
```

This demonstrates all the mandatory requirements:
- ✅ Agentic workflow (NOT a chatbot)
- ✅ Tool usage
- ✅ Memory with contradiction detection
- ✅ Failure handling
- ✅ Native language (Odia)

---

## Exit

Type `exit` or `quit` to stop the demo.
