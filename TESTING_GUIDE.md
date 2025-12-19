# Testing Guide - Odia Voice Agent

## Quick Start

### 1. Install Dependencies
```bash
cd "d:\Antigravity Projects\AiAPP\odia_agent"
pip install -r requirements.txt
```

### 2. Run the System
```bash
python main.py
```

## Test Scenarios

### Test 1: Successful Scheme Identification ✅

**Steps**:
1. System greets in Odia
2. Speak: **"ମୁଁ ସରକାରୀ ଯୋଜନା ଚାହୁଁଛି"** (I want government scheme)
3. Agent asks for age - Say: **"68 ବର୍ଷ"** (68 years)
4. Agent asks for income - Say: **"18000 ଟଙ୍କା"** (18000 rupees)
5. Agent asks for location - Say: **"ଓଡ଼ିଶା"** (Odisha)
6. Agent finds Madhu Babu Pension scheme
7. Ask for application steps

**Expected**: Agent provides scheme details and application steps in Odia voice

---

### Test 2: Missing Information Handling ⚠️

**Steps**:
1. Say: **"ମୁଁ ଯୋଜନା ଚାହୁଁଛି"** (I want scheme)
2. When asked for age, say: **"ମୁଁ ଜାଣେ ନାହିଁ"** (I don't know)
3. Agent should handle gracefully

**Expected**: Agent provides general scheme list and exits gracefully without crashing

---

### Test 3: Contradiction Detection 🔄

**Steps**:
1. Say: **"ମୋର ଆୟ 300000"** (My income 300000)
2. Later say: **"ମୋର ଆୟ 80000"** (My income 80000)
3. Agent should detect contradiction

**Expected**: Agent asks for clarification and rechecks eligibility with correct value

---

## System Architecture

**Reasoning**: Rule-based (no external LLM required)
- Planner uses rule-based logic to determine next action
- Evaluator uses rule-based logic to assess results
- Information extraction uses regex pattern matching

**Voice Pipeline**:
- STT: Whisper (Odia)
- TTS: gTTS (Odia)

**Tools**:
- Eligibility Engine: Matches user info with scheme criteria
- Scheme Information: Retrieves scheme details from JSON database

---

## Debug Mode

The system logs all activity to `agent.log`. Check this file for:
- STT transcriptions
- Agent state transitions
- Tool invocations
- Memory updates

---

## Notes

- System uses **rule-based reasoning** for demonstration
- No external LLM or API dependencies
- All processing is local
- Mock data for government schemes
- Designed to demonstrate agentic workflow principles
