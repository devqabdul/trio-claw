# SKILL: Intent Classification (Enhanced v2.0)

## PURPOSE
Classify the primary intent of parent's message.

**Enhanced with:**
- Enrichment refinement
- Multi-intent support
- Learning pattern extraction

---

## INTENT CATEGORIES

1. **informational** - Questions, how-to queries
2. **complaint** - Something broken/failed
3. **hardship** - Financial difficulties  
4. **confusion** - Don't understand
5. **feature_request** - Suggestions

---

## OUTPUT

```json
{
  "intent_category": "string",
  "confidence_score": 0.0-1.0,
  "sub_type": "short phrase",
  "multi_intent_flag": false,
  "secondary_intent": null,
  "refined_by_enrichment": false,
  "reasoning_summary": "explanation"
}
```

---

## ENRICHMENT REFINEMENT (NEW)

If enrichment found solutions:
- "complaint" + documented solution found → may refine to "informational"
- Add sub_type: "known_issue_with_solution"
- Set refined_by_enrichment = true

This prevents unnecessary escalation when docs exist.

---

## LEARNING PATTERNS

Track in MEMORY.md:
- Keyword combinations → intent mappings
- Tone + words → intent patterns  
- Context clues that improve accuracy
- Enrichment impact on classification

Weekly review refines rules.

---

*Classifies intent. Learns patterns. Enrichment refines.*
