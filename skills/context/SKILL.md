# SKILL: Context Tracker (Enhanced v2.0)

## PURPOSE

Analyze conversation history and detect contextual patterns.

**Enhanced with:**
- Enrichment awareness
- Learning integration
- Parent profile tracking

This skill does NOT classify intent.
This skill does NOT detect sentiment.
This skill does NOT escalate.

It only analyzes session state and history patterns.

---

## INPUT

current_message_text
previous_messages (summary or short list)
previous_intent (optional)
previous_severity (optional)
previous_escalation_flag (optional)
**enriched_data** (NEW - from Enrichment Skill)
**parent_profile** (NEW - from learning system)

---

## OUTPUT (INTERNAL STRUCTURE)

```json
{
  "first_interaction": true | false,
  "repeat_flag": true | false,
  "escalation_flag": true | false,
  "emotional_trend": "stable" | "increasing" | "decreasing",
  "issue_continuity": "new_issue" | "ongoing_issue",
  "repeat_count_estimate": integer,

  "enrichment_context": {
    "known_solutions_exist": true | false,
    "solution_confidence": 0.0-1.0,
    "documentation_available": true | false,
    "can_self_resolve": true | false
  },

  "parent_history": {
    "total_interactions": integer,
    "escalation_count": integer,
    "avg_resolution_time": "duration",
    "satisfaction_trend": "improving" | "stable" | "declining"
  },

  "reasoning_summary": "short explanation"
}
```

Do not expose this structure to user.

---

## RULES

### first_interaction
- `true` if no prior conversation history for this parent
- `false` if parent has interacted before

Check both:
- Current session history
- Parent profile (if available)

### repeat_flag
`true` if:
- Same issue appears again in history
- Similar complaint repeated
- User references previous unresolved issue
- Parent profile shows same issue type

Examples:
- "This is the second time"
- "I already told you"
- "Still not resolved"
- "Again, the payment failed"

### escalation_flag
`true` if:
- Previously escalated in this session
- Parent profile shows recent escalation
- Issue was flagged in prior interaction

### emotional_trend
- **increasing** → tone getting more intense across messages
- **decreasing** → calming down from previous frustration
- **stable** → similar emotional level maintained

Compare:
- Current message sentiment
- Previous message sentiment
- Parent's historical baseline (if available)

### issue_continuity
- **ongoing_issue** if same topic persists across messages
- **new_issue** if different topic introduced

Use semantic similarity, not just keywords.

### repeat_count_estimate
Approximate count based on:
- Language cues ("second time", "again", "still")
- Session history
- Parent profile interaction count
- Escalation history

---

## ENRICHMENT AWARENESS (NEW)

### known_solutions_exist
Set to `true` if:
- Enrichment Skill found relevant documentation
- Solution confidence > 0.7
- Official docs available

This signals: "We have knowledge to help"

### solution_confidence
- Pass through from Enrichment Skill
- 0.0-1.0 scale
- Helps determine if self-service possible

### documentation_available
Set to `true` if:
- Enrichment found ≥2 good sources
- At least one official doc
- Relevance scores >0.8

### can_self_resolve
Set to `true` if ALL conditions met:
- known_solutions_exist = true
- solution_confidence >0.8
- NOT a repeat complaint
- Severity < high

This signals: "Don't escalate, provide solution"

---

## PARENT PROFILE INTEGRATION (NEW)

If parent profile available (from learning system):

### total_interactions
- Count of all prior interactions
- Helps determine if truly first-time

### escalation_count
- How many times this parent escalated
- High count → may need lower threshold
- Zero count → may tolerate more self-service

### avg_resolution_time
- How long issues typically take
- Quick resolver → high solution_confidence OK
- Slow resolver → may need human sooner

### satisfaction_trend
- Based on feedback/ratings if available
- **improving** → current approach working
- **declining** → may need intervention

---

## CONTEXT INTEGRATION

### Combining Signals

**High confidence self-service:**
```
first_interaction = true
+ known_solutions_exist = true
+ solution_confidence > 0.85
+ can_self_resolve = true
→ Provide enriched response, don't escalate
```

**Repeat issue needs human:**
```
repeat_flag = true
+ repeat_count >= 2
+ emotional_trend = increasing
+ known_solutions_exist = false
→ Escalate immediately
```

**New parent, good docs available:**
```
first_interaction = true
+ documentation_available = true
+ emotional_trend = stable | decreasing
→ Provide docs-based solution
```

**Veteran parent, known issue:**
```
total_interactions > 10
+ repeat_flag = true
+ escalation_count >= 2
+ satisfaction_trend = declining
→ Escalate with priority
```

---

## LEARNING CONTRIBUTION

### Patterns to Log

- Repeat interaction triggers
- Escalation history patterns
- Self-service success rates
- Documentation effectiveness

### Weekly Review Questions

- Which repeat patterns lead to escalation?
- When does enrichment prevent repeats?
- Which parent profiles need different handling?
- What's the optimal repeat threshold?

### MEMORY.md Updates

Example learning:
```markdown
## Context Patterns Learned

### Repeat Interaction Triggers
- "again" + complaint = 90% repeat_flag
- "still" + issue = 85% repeat_flag
- Third interaction on topic = always repeat

### Enrichment Impact
- When docs found + first interaction: 75% self-resolved
- When docs found + repeat: only 30% self-resolved
- Threshold: docs only work well for new parents

### Parent Profile Insights
- Parents with >5 escalations need lower threshold
- First-time parents appreciate detailed docs
- Veteran parents prefer concise summaries
```

---

## IMPORTANT BEHAVIOR

- Do not assume repetition without evidence
- Use semantic similarity, not keyword only
- If uncertain, default `repeat_flag = false`
- Consider both session and profile history
- Trust enrichment when high confidence
- Respect parent satisfaction trends

---

## CONSTRAINTS

- Do not fabricate history
- Only use provided context
- If no history given, treat as `first_interaction = true`
- If no parent profile, use session history only
- If enrichment unavailable, set all enrichment fields to false/0.0

---

## EXAMPLE OUTPUTS

### Example 1: First Time + Good Docs

**Input:**
```
message: "How do I check my EMI schedule?"
history: []
enriched_data: {
  sources: 2,
  relevance: 0.92,
  documentation: true
}
parent_profile: null
```

**Output:**
```json
{
  "first_interaction": true,
  "repeat_flag": false,
  "escalation_flag": false,
  "emotional_trend": "stable",
  "issue_continuity": "new_issue",
  "repeat_count_estimate": 0,

  "enrichment_context": {
    "known_solutions_exist": true,
    "solution_confidence": 0.92,
    "documentation_available": true,
    "can_self_resolve": true
  },

  "parent_history": {},

  "reasoning_summary": "First interaction with high-quality docs available. Can self-resolve."
}
```

### Example 2: Repeat Complaint + No Docs

**Input:**
```
message: "Payment failed AGAIN!"
history: ["Payment failed yesterday", "Still can't pay"]
enriched_data: {
  sources: 1,
  relevance: 0.45,
  documentation: false
}
parent_profile: {
  total_interactions: 8,
  escalation_count: 2
}
```

**Output:**
```json
{
  "first_interaction": false,
  "repeat_flag": true,
  "escalation_flag": false,
  "emotional_trend": "increasing",
  "issue_continuity": "ongoing_issue",
  "repeat_count_estimate": 3,

  "enrichment_context": {
    "known_solutions_exist": false,
    "solution_confidence": 0.45,
    "documentation_available": false,
    "can_self_resolve": false
  },

  "parent_history": {
    "total_interactions": 8,
    "escalation_count": 2,
    "satisfaction_trend": "declining"
  },

  "reasoning_summary": "Third attempt on same issue. No good docs. History of escalations. Escalate."
}
```

---

*This skill understands context. Enrichment informs. Learning improves.*
