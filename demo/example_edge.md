# Example: Edge Case - Contradictory Input

## Scenario
User provides contradictory information and system detects and resolves it.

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
ମୁଁ ସ୍ୱାସ୍ଥ୍ୟ ଯୋଜନା ଚାହୁଁଛି। ମୋର ବୟସ 35 ଏବଂ ମୋର ଆୟ 600,000 ଟଙ୍କା।
```
**Translation**: I want a health scheme. My age is 35 and my income is 600,000 rupees.

**Memory Update**:
- age = 35
- income = 600000

**Agent State**: PLANNING
- Extracted age and income
- Need more information
- Next action: ask_info

**Agent** (Voice in Odia):
```
ବୁଝିଲି। ଆପଣଙ୍କର ଲିଙ୍ଗ କ'ଣ ଏବଂ ଆପଣ କେଉଁଠାରେ ରୁହନ୍ତି?
```
**Translation**: Understood. What is your gender and where do you live?

---

### Turn 3

**User** (Voice in Odia):
```
ମୁଁ ମହିଳା ଏବଂ ମୁଁ ଓଡ଼ିଶାରେ ରୁହେ।
```
**Translation**: I am a woman and I live in Odisha.

**Memory Update**:
- gender = "ମହିଳା"
- location = "ଓଡ଼ିଶା"

**Agent State**: PLANNING
- Have sufficient information
- Next action: check_eligibility

**Agent State**: EXECUTING
- Tool: check_eligibility
- Params: {age: 35, income: 600000, gender: "ମହିଳା", location: "ଓଡ଼ିଶା"}
- Result: [] (empty - income too high for most schemes)

**Agent State**: EVALUATING
- No schemes found
- Income 600,000 exceeds limits for most schemes
- Next: inform user

**Agent** (Voice in Odia):
```
ଆପଣଙ୍କ ସୂଚନା ଅନୁସାରେ, ଆପଣଙ୍କ ଆୟ ଅଧିକାଂଶ ଯୋଜନା ପାଇଁ ସୀମାଠାରୁ ଅଧିକ। ବିଜୁ ସ୍ୱାସ୍ଥ୍ୟ କଲ୍ୟାଣ ଯୋଜନା ପାଇଁ ସର୍ବାଧିକ ଆୟ 500,000 ଟଙ୍କା। ଆପଣଙ୍କର ଆୟ 600,000 ଟଙ୍କା ସଠିକ୍ କି?
```
**Translation**: According to your information, your income is above the limit for most schemes. For Biju Swasthya Kalyan Yojana, the maximum income is 500,000 rupees. Is your income of 600,000 rupees correct?

---

### Turn 4

**User** (Voice in Odia):
```
ଓହ, ମୁଁ ଭୁଲ କହିଲି। ମୋର ଆୟ 400,000 ଟଙ୍କା।
```
**Translation**: Oh, I said wrong. My income is 400,000 rupees.

**Memory Update**: income = 400000

**Contradiction Detected**:
```json
{
  "field": "income",
  "old_value": 600000,
  "new_value": 400000,
  "timestamp": "2025-12-20T00:15:00"
}
```

**Agent State**: PLANNING
- Contradiction detected in income
- User corrected themselves
- Clear contradiction list
- Recheck eligibility with new value

**Agent** (Voice in Odia):
```
ଧନ୍ୟବାଦ ସଠିକ୍ ସୂଚନା ପାଇଁ। ମୁଁ 400,000 ଟଙ୍କା ଆୟ ସହିତ ପୁଣି ଯାଞ୍ଚ କରୁଛି।
```
**Translation**: Thank you for the correct information. I am checking again with 400,000 rupees income.

**Agent State**: EXECUTING
- Tool: check_eligibility
- Params: {age: 35, income: 400000, gender: "ମହିଳା", location: "ଓଡ଼ିଶା"}
- Result: [Biju Swasthya Kalyan Yojana]

**Agent** (Voice in Odia):
```
ଆପଣ ବିଜୁ ସ୍ୱାସ୍ଥ୍ୟ କଲ୍ୟାଣ ଯୋଜନା ପାଇଁ ଯୋଗ୍ୟ। ଏହା ବାର୍ଷିକ ₹5 ଲକ୍ଷ ସ୍ୱାସ୍ଥ୍ୟ କଭରେଜ୍ ପ୍ରଦାନ କରେ।
```
**Translation**: You are eligible for Biju Swasthya Kalyan Yojana. It provides annual ₹5 lakh health coverage.

---

### Turn 5

**User** (Voice in Odia):
```
ଭଲ। କିନ୍ତୁ ମୋର ବୟସ ପ୍ରକୃତରେ 40।
```
**Translation**: Good. But my age is actually 40.

**Memory Update**: age = 40

**Contradiction Detected**:
```json
{
  "field": "age",
  "old_value": 35,
  "new_value": 40,
  "timestamp": "2025-12-20T00:16:00"
}
```

**Agent State**: PLANNING
- Another contradiction detected
- User changing age
- Need to confirm and recheck

**Agent** (Voice in Odia):
```
ମୁଁ ଦେଖୁଛି ଆପଣ ପୂର୍ବରୁ ବୟସ 35 କହିଥିଲେ, ବର୍ତ୍ତମାନ 40 କହୁଛନ୍ତି। ମୁଁ ନିଶ୍ଚିତ କରିବାକୁ ଚାହେଁ - ଆପଣଙ୍କର ସଠିକ୍ ବୟସ 40 ବର୍ଷ କି?
```
**Translation**: I see you previously said age 35, now saying 40. I want to confirm - is your correct age 40 years?

---

### Turn 6

**User** (Voice in Odia):
```
ହଁ, 40 ସଠିକ୍।
```
**Translation**: Yes, 40 is correct.

**Memory Update**: age = 40 (confirmed)
**Contradictions Cleared**

**Agent State**: PLANNING
- Confirmed age = 40
- Need to recheck eligibility with updated age
- Next action: check_eligibility

**Agent State**: EXECUTING
- Tool: check_eligibility
- Params: {age: 40, income: 400000, gender: "ମହିଳା", location: "ଓଡ଼ିଶା"}
- Result: [Biju Swasthya Kalyan Yojana] (same result)

**Agent** (Voice in Odia):
```
ଧନ୍ୟବାଦ। 40 ବର୍ଷ ବୟସ ସହିତ ମଧ୍ୟ ଆପଣ ବିଜୁ ସ୍ୱାସ୍ଥ୍ୟ କଲ୍ୟାଣ ଯୋଜନା ପାଇଁ ଯୋଗ୍ୟ। ଆପଣ ଏହି ଯୋଜନା ପାଇଁ କିପରି ଆବେଦନ କରିବେ ଜାଣିବାକୁ ଚାହାଁନ୍ତି କି?
```
**Translation**: Thank you. Even with age 40, you are eligible for Biju Swasthya Kalyan Yojana. Would you like to know how to apply for this scheme?

---

### Turn 7

**User** (Voice in Odia):
```
ହଁ, ଦୟାକରି।
```
**Translation**: Yes, please.

**Agent State**: EXECUTING
- Tool: get_application_steps
- Params: {scheme_id: "BIJU_SWASTHYA_KALYAN"}

**Agent** (Voice in Odia):
```
ବିଜୁ ସ୍ୱାସ୍ଥ୍ୟ କଲ୍ୟାଣ ଯୋଜନା ପାଇଁ ଆବେଦନ କରିବାକୁ:

1. ଜିଲ୍ଲା ସ୍ୱାସ୍ଥ୍ୟ କାର୍ଯ୍ୟାଳୟକୁ ଯାଆନ୍ତୁ
2. ଆୟ ପ୍ରମାଣପତ୍ର ଆଣନ୍ତୁ
3. ପରିବାର ପରିଚୟ ପତ୍ର ଦାଖଲ କରନ୍ତୁ
4. ସ୍ୱାସ୍ଥ୍ୟ କାର୍ଡ ପାଆନ୍ତୁ

ଆପଣଙ୍କୁ ଆଉ କିଛି ସାହାଯ୍ୟ ଦରକାର କି?
```
**Translation**: To apply for Biju Swasthya Kalyan Yojana:
1. Visit district health office
2. Bring income certificate
3. Submit family identity card
4. Get health card

Do you need any other help?

---

### Turn 8

**User** (Voice in Odia):
```
ନା, ଧନ୍ୟବାଦ।
```
**Translation**: No, thank you.

**Agent State**: COMPLETED

**Agent** (Voice in Odia):
```
ଧନ୍ୟବାଦ! ଆଉ ଦେଖା ହେବ।
```
**Translation**: Thank you! See you again.

---

## Summary

**Outcome**: ✅ Success (After Contradiction Resolution)

**Contradictions Detected**: 2
1. Income: 600,000 → 400,000
2. Age: 35 → 40

**Agent Performance**:
- ✅ Detected both contradictions
- ✅ Asked for clarification each time
- ✅ Rechecked eligibility after corrections
- ✅ Maintained conversation flow despite changes
- ✅ Successfully helped user after resolution

**Recovery Mechanisms Used**:
1. Contradiction detection in memory manager
2. Explicit clarification questions
3. Recheck eligibility with updated values
4. Clear communication about changes

**Tools Used**:
1. check_eligibility (3 times - initial + 2 rechecks)
2. get_application_steps

**Memory State** (Final):
```json
{
  "age": 40,
  "income": 400000,
  "gender": "ମହିଳା",
  "location": "ଓଡ଼ିଶା"
}
```

**Contradictions** (Resolved):
```json
[]
```

**Conversation Turns**: 8
**Duration**: ~3.5 minutes

## Key Learnings

This demonstrates the system's ability to:
- Detect contradictions in user input
- Ask for clarification without being confrontational
- Recheck eligibility when information changes
- Maintain helpful tone despite user errors
- Successfully complete goal after resolving contradictions
- Track multiple contradictions in same conversation
