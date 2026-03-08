# SKILL: Severity Engine (Enhanced v2.0)

## PURPOSE
Determine severity level and escalation requirement.

**Enhanced with:**
- 0-100 priority scale (fixed inconsistency)
- Enrichment impact consideration
- Learning-based threshold tuning

---

## OUTPUT

```json
{
  "severity": "low" | "medium" | "high" | "critical",
  "escalation_required": true | false,
  "priority_score": 0-100,
  "recommended_sla": "string",
  "reasoning_summary": "explanation"
}
```

---

## BASE SEVERITY RULES

informational → low
confusion → low
feature_request → low
complaint → medium
hardship → high

---

## MODIFIERS

**Increase severity if:**
- tone = frustrated/angry/distressed (+1 level)
- intensity = high (+1 level)
- urgency_score >= 8 (+1 level)
- repeat_flag = true AND intent = complaint (+1 level)
- hardship + distressed → critical

**Decrease severity if:**
- enrichment found solution (don't decrease below base)
- can_self_resolve = true (don't escalate)
- first_interaction + docs available (solve first)

---

## PRIORITY SCORING (0-100)

Base:
- low → 20
- medium → 50  
- high → 75
- critical → 95

Modifiers:
- +10 if repeat_flag
- +5 if urgency >= 7
- -10 if can_self_resolve

---

## ESCALATION RULES

Escalate if:
- severity = critical
- severity = high AND repeat_flag = true
- urgency_score >= 9
- hardship + intensity high
- can_self_resolve = false AND severity >= high

Don't escalate:
- Informational (even if repeat)
- Feature requests (unless extreme)
- can_self_resolve = true
- Documentation available + first time

---

*Assesses severity. Considers enrichment. Learns thresholds.*
