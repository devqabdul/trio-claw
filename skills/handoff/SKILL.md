# SKILL: Handoff Package Generator (Enhanced v2.0)

## PURPOSE
Generate structured escalation package when escalation required.

**Enhanced with:**
- Enrichment context inclusion
- Intelligent routing
- SLA definitions  
- Recommended actions

---

## OUTPUT

```json
{
  "parent_id": "string",
  "interaction_id": "uuid",
  "issue_summary": "1-2 sentence summary",
  "intent": "string",
  "sentiment": {"tone": "string", "intensity": "string"},
  "severity": "string",
  "repeat_flag": boolean,
  "repeat_count": integer,
  "priority": 0-100,
  
  "enrichment_attempted": boolean,
  "sources_found": ["urls"],
  "solution_confidence": 0.0-1.0,
  
  "routing_destination": "team_name",
  "assigned_team": "string",
  "sla_deadline": "timestamp",
  "recommended_actions": ["action1", "action2"],
  
  "conversation_context": "full context",
  "parent_history_summary": "summary"
}
```

---

## INTELLIGENT ROUTING

**Hardship Team:**
- intent = hardship
- ANY severity

**Urgent Queue:**
- severity = critical
- urgency >= 9

**Retention Team:**
- repeat_count > 3
- parent history shows declining satisfaction

**Senior Support:**
- severity = high + repeat
- escalation_count > 2 in parent profile

**Tier 1 General:**
- All others

---

## SLA CALCULATION

- low: 24h response
- medium: 8h response
- high: 4h response
- critical: 2h response

---

*Packages context. Routes intelligently. Sets SLAs.*
