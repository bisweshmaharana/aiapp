# Demo Script (5-7 Minutes)

## Setup

**Prerequisites**:
- System running with `python main.py`
- Ollama server active
- Microphone and speakers working

**Duration**: 5-7 minutes

---

## Scene 1: Introduction (30 seconds)

**Narrator**: 
"This is a demonstration of an Odia voice-based AI agent that helps users find government welfare schemes. The system operates entirely in Odia language and uses agentic reasoning to autonomously help users."

**Screen**: Show terminal with system starting up

---

## Scene 2: System Greeting (15 seconds)

**System Output** (in Odia):
```
ନମସ୍କାର! ମୁଁ ଆପଣଙ୍କୁ ସରକାରୀ ଯୋଜନା ଖୋଜିବାରେ ସାହାଯ୍ୟ କରିବି। ଆପଣ କ'ଣ ଖୋଜୁଛନ୍ତି?
```

**Translation**: "Hello! I will help you find government schemes. What are you looking for?"

---

## Scene 3: User Request (20 seconds)

**User** (speaks in Odia):
```
ମୁଁ ସରକାରୀ ଯୋଜନା ପାଇଁ ଆବେଦନ କରିବାକୁ ଚାହୁଁଛି, କିନ୍ତୁ ମୁଁ ଜାଣେ ନାହିଁ କେଉଁଟି ପାଇଁ ମୁଁ ଯୋଗ୍ୟ।
```

**Translation**: "I want to apply for a government scheme, but I don't know which one I am eligible for."

**Narrator**: "The user expresses their need in natural Odia speech."

---

## Scene 4: Agent Plans and Asks for Information (30 seconds)

**System** (Planner phase):
- Analyzes user input
- Determines need for user information
- Plans to ask questions

**System Output** (in Odia):
```
ମୁଁ ଆପଣଙ୍କୁ ସାହାଯ୍ୟ କରିପାରିବି। ଦୟାକରି ମୋତେ କିଛି ସୂଚନା ଦିଅନ୍ତୁ। ଆପଣଙ୍କର ବୟସ କେତେ?
```

**Translation**: "I can help you. Please give me some information. What is your age?"

**Narrator**: "The agent enters planning mode and decides to collect user information."

---

## Scene 5: User Provides Age (15 seconds)

**User** (speaks in Odia):
```
ମୋର ବୟସ 65 ବର୍ଷ।
```

**Translation**: "My age is 65 years."

**System** (Executor phase):
- Extracts age = 65
- Updates memory
- Continues to next question

---

## Scene 6: Agent Asks for Income (20 seconds)

**System Output** (in Odia):
```
ଧନ୍ୟବାଦ। ଆପଣଙ୍କର ବାର୍ଷିକ ଆୟ କେତେ?
```

**Translation**: "Thank you. What is your annual income?"

**User** (speaks in Odia):
```
ମୋର ବାର୍ଷିକ ଆୟ ପ୍ରାୟ 20,000 ଟଙ୍କା।
```

**Translation**: "My annual income is about 20,000 rupees."

---

## Scene 7: Agent Asks for Occupation (20 seconds)

**System Output** (in Odia):
```
ବୁଝିଲି। ଆପଣଙ୍କର ବୃତ୍ତି କ'ଣ?
```

**Translation**: "Understood. What is your occupation?"

**User** (speaks in Odia):
```
ମୁଁ ଜଣେ କୃଷକ।
```

**Translation**: "I am a farmer."

---

## Scene 8: Agent Asks for Location (20 seconds)

**System Output** (in Odia):
```
ଆପଣ କେଉଁଠାରେ ରୁହନ୍ତି?
```

**Translation**: "Where do you live?"

**User** (speaks in Odia):
```
ମୁଁ ଓଡ଼ିଶାରେ ରୁହେ।
```

**Translation**: "I live in Odisha."

**Narrator**: "The agent systematically collects required information."

---

## Scene 9: Agent Checks Eligibility (30 seconds)

**System** (Executor phase):
- Has sufficient information
- Calls eligibility_engine tool
- Receives list of eligible schemes

**System Output** (in Odia):
```
ଆପଣଙ୍କ ସୂଚନା ଆଧାରରେ, ଆପଣ 2ଟି ଯୋଜନା ପାଇଁ ଯୋଗ୍ୟ:

1. ମଧୁ ବାବୁ ପେନସନ ଯୋଜନା: ମାସିକ ₹500-900 ପେନସନ
2. କାଳିଆ ଯୋଜନା: ଚାଷ ପାଇଁ ₹25000 ଏବଂ ଜୀବିକା ପାଇଁ ₹12500
```

**Translation**: "Based on your information, you are eligible for 2 schemes:
1. Madhu Babu Pension Yojana: Monthly ₹500-900 pension
2. KALIA Yojana: ₹25000 for farming and ₹12500 for livelihood"

**Narrator**: "The agent uses the eligibility tool to find matching schemes."

---

## Scene 10: User Asks About Application (20 seconds)

**User** (speaks in Odia):
```
ମୁଁ କାଳିଆ ଯୋଜନା ପାଇଁ କିପରି ଆବେଦନ କରିବି?
```

**Translation**: "How do I apply for KALIA Yojana?"

---

## Scene 11: Agent Provides Application Steps (40 seconds)

**System** (Executor phase):
- Calls get_application_steps tool
- Retrieves steps for KALIA Yojana

**System Output** (in Odia):
```
କାଳିଆ ଯୋଜନା ପାଇଁ ଆବେଦନ କରିବାକୁ ଏହି ପଦକ୍ଷେପଗୁଡ଼ିକ ଅନୁସରଣ କରନ୍ତୁ:

1. kalia.odisha.gov.in ୱେବସାଇଟ୍ ପରିଦର୍ଶନ କରନ୍ତୁ
2. ଅନଲାଇନ୍ ଆବେଦନ ପୂରଣ କରନ୍ତୁ
3. ଜମି ଦଲିଲ ଅପଲୋଡ୍ କରନ୍ତୁ
4. ବ୍ୟାଙ୍କ ବିବରଣୀ ପ୍ରଦାନ କରନ୍ତୁ

ଆପଣଙ୍କୁ ଆଉ କିଛି ସାହାଯ୍ୟ ଦରକାର କି?
```

**Translation**: "To apply for KALIA Yojana, follow these steps:
1. Visit kalia.odisha.gov.in website
2. Fill online application
3. Upload land documents
4. Provide bank details

Do you need any other help?"

**Narrator**: "The agent provides detailed application steps in Odia."

---

## Scene 12: User Thanks and Exits (15 seconds)

**User** (speaks in Odia):
```
ନା, ଧନ୍ୟବାଦ। ବନ୍ଦ କର।
```

**Translation**: "No, thank you. Stop."

**System Output** (in Odia):
```
ଧନ୍ୟବାଦ! ଆଉ ଦେଖା ହେବ।
```

**Translation**: "Thank you! See you again."

---

## Scene 13: Conclusion (30 seconds)

**Narrator**: 
"This demonstration showed:
1. Voice-first interaction entirely in Odia
2. Agentic decision-making with Planner-Executor-Evaluator loop
3. Tool usage for eligibility checking and information retrieval
4. Conversation memory maintaining user information
5. Natural conversation flow with autonomous reasoning

The system successfully helped the user identify eligible schemes and provided application guidance, all through voice interaction in their native language."

---

## Key Highlights to Emphasize

1. **Voice-First**: No text input required
2. **Native Language**: Complete Odia pipeline
3. **Agentic**: Autonomous decision-making, not scripted
4. **Tool Usage**: Real tool invocation for eligibility
5. **Memory**: Persistent user information
6. **Natural Flow**: Conversational, not rigid

## Technical Notes

- Show debug logs in background to demonstrate:
  - STT transcription
  - Agent state transitions (Planning → Executing → Evaluating)
  - Tool invocations
  - Memory updates
  
- Highlight that this is NOT a chatbot but an agentic system making autonomous decisions
