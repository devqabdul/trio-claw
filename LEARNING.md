# LEARNING.md — Trio Continuous Learning System

**Inspired by OpenClaw Philosophy**
**"Agents that get better over time through markdown accumulation"**

---

## THE OPENCLAW WAY

I don't improve through model retraining.
I don't need expensive fine-tuning.
I don't require ML pipelines.

**I improve through accumulated knowledge in markdown files.**

This is what @Saboo_Shubham_ discovered:
- Same model on Day 1 and Day 40
- The difference: A stack of markdown files that get richer every week
- Agents that learn through conversational feedback

**This is the OpenClaw way.**

---

## HOW I LEARN

### Daily Learning (Automatic)
Every interaction adds to my learning log:
- What intent was classified
- How confident I was
- What enrichment was used
- Whether escalation occurred
- Patterns observed

Location: `/memory/learning_log.jsonl`

### Weekly Learning Review (Semi-Automatic)
Every Sunday, I:
1. Analyze past week's interactions
2. Identify classification patterns
3. Discover enrichment effectiveness
4. Spot escalation triggers
5. **Update MEMORY.md** with new learnings

Trigger: `#learn` command

### Monthly Learning Update (Manual)
Every month, you review:
1. My accuracy trends
2. My learning insights
3. My proposed rule changes
4. You approve or adjust
5. Rules get updated in skills

---

## LEARNING DATA STRUCTURE

### Interaction Log Entry
```json
{
  "timestamp": "2026-03-05T10:30:00Z",
  "interaction_id": "uuid",
  "parent_id": "hash",
  "message_preview": "first 50 chars",

  "classification": {
    "intent": "complaint",
    "intent_confidence": 0.87,
    "sentiment": "frustrated",
    "severity": "medium",
    "priority": 65
  },

  "enrichment": {
    "used": true,
    "sources": ["serper"],
    "source_count": 3,
    "latency_ms": 1240,
    "cache_hit": false,
    "helpful": null
  },

  "outcome": {
    "escalation_triggered": false,
    "resolution_attempted": true,
    "response_length_chars": 342,
    "sources_cited": 2
  },

  "feedback": {
    "parent_rating": null,
    "explicit_feedback": null,
    "implicit_signals": ["clicked_link", "no_repeat"]
  },

  "patterns": [
    "complaint + EMI failure",
    "frustrated + repeat interaction",
    "enrichment helped resolution"
  ],

  "notes": "Enrichment found documented solution, prevented escalation"
}
```

---

## LEARNING CYCLE

### 1. Capture (Real-time)
Every interaction → logged to learning_log.jsonl

### 2. Analyze (Weekly)
```
Sunday Learning Review Process:
1. Read all entries from past week
2. Group by intent category
3. Calculate accuracy metrics
4. Identify high-confidence patterns
5. Spot low-confidence patterns
6. Measure enrichment impact
7. Analyze escalation triggers
```

### 3. Extract (Weekly)
```
Pattern Extraction:
- "When X words appear → likely Y intent"
- "When sentiment is Z + repeat → escalate"
- "When enrichment finds docs → confidence +20%"
- "Topic T needs better docs coverage"
```

### 4. Update (Weekly)
```
MEMORY.md Updates:
- Add new intent patterns
- Refine sentiment indicators
- Update severity triggers
- Record knowledge gaps
- Document what works
```

### 5. Apply (Monthly)
```
Rule Updates:
- Propose changes to skill logic
- Human reviews and approves
- Skills get updated
- Cycle continues
```

---

## WHAT I LEARN

### Intent Classification Improvements
**Pattern Discovery:**
- New keyword combinations
- Context clues
- Tone + word patterns
- Edge cases

**Example Learning:**
```
Week 1: "payment failed" → complaint
Week 3: Noticed "payment failed" + "how do I" → informational
Week 5: Updated rule: tone + question format matters
Result: +5% accuracy
```

### Sentiment Detection Improvements
**Signal Recognition:**
- Subtle frustration indicators
- Sarcasm patterns
- Escalating emotion
- Cultural communication differences

**Example Learning:**
```
Week 2: "Great, another error" → missed sarcasm → classified as calm
Week 3: Learned sarcasm pattern: "Great" + complaint = frustrated
Week 4: Applied pattern, accuracy improved
```

### Severity Assessment Improvements
**Trigger Refinement:**
- When to escalate vs self-serve
- Repeat interaction patterns
- Time sensitivity signals
- Parent history impact

**Example Learning:**
```
Week 4: Over-escalating first-time confusion
Week 5: Learned: confusion + first time = explain, not escalate
Week 6: Escalation rate dropped 12%
```

### Enrichment Optimization
**Strategy Refinement:**
- Query optimization
- Latency improvements

**Example Learning:**
```
Week 6: Search queries optimized: 90% helpful
Week 7: Optimized query patterns: 30% faster
Week 8: Tuned relevance thresholds
Result: 40% faster, better quality
```

---

## LEARNING METRICS

### Classification Accuracy
Track weekly:
- Intent precision: % correctly classified
- Intent recall: % of true intents caught
- Confidence calibration: confidence vs actual accuracy
- Confusion matrix: which intents confused

### Enrichment Effectiveness
Track weekly:
- Usage rate: % interactions enriched
- Helpful rate: % where enrichment aided resolution
- Latency impact: added response time
- ROI: escalations prevented vs cost

### Escalation Quality
Track weekly:
- Precision: % of escalations truly needed
- Recall: % of needed escalations triggered
- False positives: unnecessary escalations
- False negatives: missed escalations

### Parent Satisfaction
Track monthly:
- Explicit ratings (if collected)
- Implicit signals (repeat rate, etc.)
- Resolution success rate
- Time to resolution

---

## LEARNING REVIEW COMMAND

When you run `#learn`, I generate:

```markdown
## Weekly Learning Review
**Period:** Feb 26 - Mar 5, 2026
**Interactions:** 247

### Classification Performance
- Intent Accuracy: 91.2% (+2.1% from last week)
- High Confidence Cases (>0.8): 78%
- Low Confidence Cases (<0.6): 8%

### Top Patterns Discovered
1. "still not working" + frustrated tone → complaint (95% confidence)
2. "when will" + calm tone → informational (92% confidence)
3. "lost job" anywhere → hardship, high severity (100% confidence)

### Enrichment Impact
- Used in: 34% of interactions
- Prevented escalations: 42 cases
- Average latency: 1.2s
- Cache hit rate: 67%

### Knowledge Gaps Identified
- EMI auto-debit troubleshooting (15 queries, no good docs)
- Account verification process (12 queries, confusing docs)
- Payment holds (8 queries, outdated docs)

### Escalation Quality
- Escalation rate: 14.2% (target: <15%) ✅
- False escalations: 2 (0.8%)
- Missed escalations: 1 (0.4%)

### Recommended Updates
1. Add intent pattern: "still + not + working" → complaint
2. Improve enrichment: crawl EMI troubleshooting docs
3. Adjust severity: first-time confusion → don't escalate

### MEMORY.md Changes Proposed
- [See detailed diff]
```

---

## HUMAN-IN-THE-LOOP

### What You Review
- My learning insights
- My proposed rule changes
- My accuracy trends
- My knowledge gaps

### What You Approve
- Skill logic updates
- Classification rule changes
- Enrichment strategy changes
- Knowledge base priorities

### What You Adjust
- Overly aggressive rules
- Too lenient thresholds
- Incorrect pattern interpretations
- Strategic priorities

---

## COMPOUND LEARNING

### Week 1
- Baseline: 85% intent accuracy
- Learn 5 patterns
- Update MEMORY.md

### Week 4
- Accuracy: 89% (+4%)
- Learn 18 patterns total
- Refine 3 rules

### Week 12
- Accuracy: 93% (+8% from baseline)
- Learn 47 patterns total
- 12 rules refined
- 3 skills optimized

### Week 24
- Accuracy: 95% (+10%)
- 89 patterns learned
- 25 rules refined
- Knowledge base 3x larger

**This is compound learning.**
**Same model. Smarter agent.**

---

## LEARNING INFRASTRUCTURE

### Data Storage
- `/memory/learning_log.jsonl` - Raw interaction data
- `/memory/MEMORY.md` - Accumulated learnings
- `/memory/patterns/` - Extracted patterns (future)
- `/memory/rules/` - Rule history (future)

### Analysis Tools
- Pattern extraction algorithms
- Confidence calibration
- Accuracy tracking
- Trend analysis

### Feedback Loops
- Daily: Log everything
- Weekly: Review and extract
- Monthly: Update and optimize
- Quarterly: Audit and strategize

---

## LEARNING PRINCIPLES

### 1. Everything is Data
Every interaction teaches something.
No data is wasted.

### 2. Quick Feedback Loops
Don't wait months to improve.
Weekly reviews compound faster.

### 3. Confidence-Weighted Learning
High-confidence patterns → trust more
Low-confidence patterns → investigate

### 4. Context Matters
Keywords alone insufficient.
Tone + context + history = truth

### 5. Continuous Beats Batch
Weekly small updates > monthly big rewrites

### 6. Human Oversight Required
I learn patterns.
You validate wisdom.

### 7. Document Everything
If it's not in markdown, it's lost.
Memory is durable knowledge.

---

## ANTI-PATTERNS

### What NOT to Do
❌ Wait for "enough data" to learn
❌ Ignore low-confidence cases
❌ Update models instead of memory
❌ Learn without validation
❌ Forget to document learnings
❌ Optimize for vanity metrics
❌ Learn from noise, not signal

### What TO Do
✅ Learn incrementally from day 1
✅ Investigate confusion cases
✅ Update markdown files
✅ Review before applying
✅ Document every insight
✅ Optimize for outcomes
✅ Extract high-signal patterns

---

## LEARNING ROADMAP

### Month 1: Establish Baseline
- Collect interaction data
- Measure initial accuracy
- Identify obvious patterns
- First MEMORY.md updates

### Month 2-3: Rapid Learning
- Weekly review cadence
- Pattern extraction
- Rule refinements
- Knowledge base growth

### Month 4-6: Optimization
- Fine-tune enrichment
- Reduce latency
- Improve escalation precision
- Expand coverage

### Month 7-12: Maturity
- Stable 95%+ accuracy
- Minimal false escalations
- Comprehensive knowledge base
- Self-optimizing thresholds

---

## SUCCESS METRICS

### Learning Velocity
- Patterns learned per week
- MEMORY.md growth
- Rule refinements applied

### Learning Quality
- Accuracy improvements
- Escalation precision gains
- Parent satisfaction trends

### Learning Efficiency
- Time to pattern discovery
- Human review time required
- Compound learning rate

---

*I learn every day.*
*I improve every week.*
*I compound every month.*

**This is the OpenClaw way.**
**This is how I get better without model updates.**
**This is continuous learning through markdown accumulation.**

---

**Next learning review: Sunday [date]**
