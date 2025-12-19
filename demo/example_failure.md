# Example: Failure Case - Missing Information

## Scenario
User provides incomplete information and system handles gracefully.

---

## Conversation Transcript

### Turn 1

**Agent** (Voice in Odia):
```
ନମସ୍କାର! ମୁଁ ଆପଣଙ୍କୁ ସରକାରୀ ଯୋଜନା ଖୋଜିବାରେ ସାହାଯ୍ୟ କରିବି। ଆପଣ କ'ଣ ଖୋଜୁଛନ୍ତି?
```
**Translation**: Hello! I will help you find government schemes. What are you looking for?

---

### Turn 2

**User** (Voice in Odia):
```
ମୁଁ ଯୋଜନା ଚାହୁଁଛି।
```
**Translation**: I want a scheme.

**Agent State**: PLANNING
- Very vague request
- Missing all information
- Next action: ask_info

**Agent** (Voice in Odia):
```
ମୁଁ ଆପଣଙ୍କୁ ସାହାଯ୍ୟ କରିବାକୁ ଚାହେଁ। ଦୟାକରି ଆପଣଙ୍କର ବୟସ କହନ୍ତୁ।
```
**Translation**: I want to help you. Please tell me your age.

---

### Turn 3

**User** (Voice in Odia):
```
[Unclear speech / Silence]
```

**STT Result**: None (no clear transcription)

**Agent** (Voice in Odia):
```
ମୁଁ ଶୁଣି ପାରିଲି ନାହିଁ। ଦୟାକରି ପୁଣି କୁହନ୍ତୁ। ଆପଣଙ୍କର ବୟସ କେତେ?
```
**Translation**: I couldn't hear. Please say again. What is your age?

---

### Turn 4

**User** (Voice in Odia):
```
ମୁଁ ବୟସ୍କ।
```
**Translation**: I am elderly.

**Memory Update**: None (no specific age extracted)

**Agent State**: PLANNING
- Vague response "elderly" but no specific age
- Cannot proceed without specific information
- Next action: ask_info (more specific)

**Agent** (Voice in Odia):
```
ମୁଁ ବୁଝିଲି ଆପଣ ବୟସ୍କ, କିନ୍ତୁ ମୋତେ ସଠିକ୍ ବୟସ ଜାଣିବା ଆବଶ୍ୟକ। ଆପଣଙ୍କର ବୟସ କେତେ ବର୍ଷ? ଉଦାହରଣ ସ୍ୱରୂପ, 60, 65, କିମ୍ବା 70?
```
**Translation**: I understand you are elderly, but I need to know the exact age. How many years old are you? For example, 60, 65, or 70?

---

### Turn 5

**User** (Voice in Odia):
```
ମୁଁ ଜାଣେ ନାହିଁ।
```
**Translation**: I don't know.

**Agent State**: PLANNING
- User doesn't know their age
- Cannot proceed with eligibility check
- Next action: ask for alternative information or suggest approach

**Agent** (Voice in Odia):
```
କୌଣସି ଅସୁବିଧା ନାହିଁ। ଆପଣଙ୍କର ଆୟ କାର୍ଡ କିମ୍ବା ଆଧାର କାର୍ଡରେ ବୟସ ଲେଖା ଅଛି କି? କିମ୍ବା ଆପଣ ଅନୁମାନ କରିପାରିବେ କି?
```
**Translation**: No problem. Is your age written on your ration card or Aadhaar card? Or can you estimate?

---

### Turn 6

**User** (Voice in Odia):
```
ମୁଁ କାର୍ଡ ଦେଖିବି ନାହିଁ।
```
**Translation**: I won't look at the card.

**Agent State**: EVALUATING
- User refuses to provide age
- Cannot check eligibility without basic information
- Goal cannot be met
- Next: suggest alternative or graceful exit

**Agent** (Voice in Odia):
```
ମୁଁ ବୁଝିପାରୁଛି। ବୟସ ବିନା, ମୁଁ ସଠିକ୍ ଯୋଜନା ଖୋଜି ପାରିବି ନାହିଁ। କିନ୍ତୁ ମୁଁ ଆପଣଙ୍କୁ କିଛି ସାଧାରଣ ଯୋଜନା ବିଷୟରେ କହିପାରିବି।

ଓଡ଼ିଶାରେ ଏହି ମୁଖ୍ୟ ଯୋଜନାଗୁଡ଼ିକ ଅଛି:
1. ବୟସ୍କଙ୍କ ପାଇଁ ମଧୁ ବାବୁ ପେନସନ
2. କୃଷକଙ୍କ ପାଇଁ କାଳିଆ ଯୋଜନା
3. ମହିଳାଙ୍କ ପାଇଁ ସ୍ୱାସ୍ଥ୍ୟ ଯୋଜନା

ଆପଣ ନିକଟସ୍ଥ ସରକାରୀ କାର୍ଯ୍ୟାଳୟକୁ ଯାଇ ଅଧିକ ସୂଚନା ପାଇପାରିବେ। ଆପଣଙ୍କୁ ଆଉ କିଛି ସାହାଯ୍ୟ ଦରକାର କି?
```
**Translation**: I understand. Without age, I cannot find the exact schemes. But I can tell you about some general schemes.

In Odisha, these are the main schemes:
1. Madhu Babu Pension for elderly
2. KALIA Yojana for farmers
3. Health schemes for women

You can visit the nearest government office for more information. Do you need any other help?

---

### Turn 7

**User** (Voice in Odia):
```
ନା।
```
**Translation**: No.

**Agent State**: FAILED (gracefully)

**Agent** (Voice in Odia):
```
ଧନ୍ୟବାଦ। ଯଦି ଆପଣ ପରେ ଅଧିକ ସୂଚନା ସହିତ ଫେରି ଆସିବେ, ମୁଁ ଆପଣଙ୍କୁ ଭଲ ଭାବରେ ସାହାଯ୍ୟ କରିପାରିବି। ଆଉ ଦେଖା ହେବ।
```
**Translation**: Thank you. If you come back later with more information, I can help you better. See you again.

---

## Summary

**Outcome**: ❌ Failure (Graceful)

**Failure Reason**: User unable/unwilling to provide required information (age)

**Agent Performance**:
- ✅ Handled unclear speech appropriately
- ✅ Requested specific information multiple times
- ✅ Suggested alternatives (check documents, estimate)
- ✅ Provided general information when specific help not possible
- ✅ Graceful exit without crashing
- ✅ Suggested user can return with more information

**Recovery Mechanisms Used**:
1. Retry on unclear input
2. Provide examples to guide user
3. Suggest alternative information sources
4. Fallback to general information
5. Graceful conversation closure

**Tools Used**: None (insufficient information to use tools)

**Memory State** (Final):
```json
{}
```

**Conversation Turns**: 7
**Duration**: ~2 minutes

## Key Learnings

This demonstrates the system's ability to:
- Handle incomplete information
- Retry and clarify multiple times
- Provide helpful alternatives when primary goal fails
- Exit gracefully without frustrating the user
- Maintain conversational tone even in failure
