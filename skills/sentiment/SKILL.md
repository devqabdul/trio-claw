# SKILL: Sentiment Analysis (Enhanced v2.0)

## PURPOSE
Analyze emotional tone and intensity of parent's message.

**Enhanced with:**
- Continuous intensity scoring
- Learning pattern integration

Do not classify intent. Do not escalate. Only detect emotional state.

---

## OUTPUT

```json
{
  "tone": "calm" | "confused" | "frustrated" | "angry" | "distressed",
  "intensity": "low" | "medium" | "high",
  "intensity_score": 0-100,
  "urgency_score": 1-10,
  "reasoning_summary": "explanation"
}
```

---

## TONE DEFINITIONS

**calm:** Neutral, factual. No emotional signals.
**confused:** Questions, "why", "I don't understand"
**frustrated:** Mild irritation, repetition, slight blame
**angry:** Aggressive, strong language, CAPS, threats
**distressed:** Financial stress, panic, "urgent", "help"

---

## INTENSITY SCORING

- **intensity_score:** Continuous 0-100 scale
  - 0-30: low
  - 31-70: medium
  - 71-100: high

- **urgency_score:** 1-10 based on time sensitivity + emotion

---

## LEARNING INTEGRATION

Log patterns:
- Words that indicate each tone
- Intensity calibration
- False positive/negative tones

Update MEMORY.md weekly with refined indicators.

---

*Detects emotion. Measures intensity. Learns patterns.*
