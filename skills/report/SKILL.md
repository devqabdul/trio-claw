# SKILL: Evaluation Report Generator (Enhanced v2.0)

## PURPOSE
Generate structured system performance report based on triage decisions.

**Enhanced with:**
- Enrichment metrics
- Learning insights
- Trend analysis
- Week-over-week comparison

---

## INPUT
- cases.jsonl (triage logs)
- learning_log.jsonl (learning data)
- time_range parameter (default: 7 days)

---

## METRICS COMPUTED

**Basic Metrics:**
- Total cases
- Intent distribution (%)
- Severity distribution (%)
- Escalation rate (%)
- Repeat rate (%)
- Average priority

**Enrichment Metrics (NEW):**
- Enrichment usage rate (%)
- Average sources per case
- Escalation rate WITH enrichment
- Escalation rate WITHOUT enrichment
- Improvement percentage

**Learning Metrics (NEW):**
- Intent accuracy trend
- Confidence distribution
- Pattern count growth
- MEMORY.md update frequency

**Trend Analysis (NEW):**
- Week-over-week changes
- Month-over-month trends
- Accuracy trajectory
- Escalation trend

---

## REPORT FORMAT

```
╔══════════════════════════════════════════════════════════════════════╗
║                    TRIO PERFORMANCE REPORT                           ║
╚══════════════════════════════════════════════════════════════════════╝

📊 REPORTING PERIOD
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Period:              [Start Date] → [End Date]
  Total Cases:         [N] cases
  Report Generated:    [timestamp]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📈 KEY METRICS OVERVIEW
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

┌─────────────────────────────────────────────────────────────────────┐
│ INTENT CLASSIFICATION                                                │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  Informational      [████████████████░░░░] 45.2%  (N cases)         │
│  Complaint          [████████░░░░░░░░░░░░] 22.5%  (N cases)         │
│  Hardship           [████░░░░░░░░░░░░░░░░] 12.8%  (N cases)         │
│  Confusion          [███████░░░░░░░░░░░░░] 15.3%  (N cases)         │
│  Feature Request    [██░░░░░░░░░░░░░░░░░░]  4.2%  (N cases)         │
│                                                                       │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│ SEVERITY DISTRIBUTION                                                │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  🟢 Low             [████████████████████░] 55%    (N cases)         │
│  🟡 Medium          [██████████░░░░░░░░░░] 30%    (N cases)         │
│  🟠 High            [████░░░░░░░░░░░░░░░░] 12%    (N cases)         │
│  🔴 Critical        [█░░░░░░░░░░░░░░░░░░░]  3%    (N cases)         │
│                                                                       │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│ ESCALATION METRICS                                                   │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  Escalation Rate:           13.7%  ✓ (Target: <15%)                 │
│  Auto-Resolved:             86.3%                                    │
│  Average Priority Score:    42/100                                   │
│  Repeat Interactions:       8.2%                                     │
│                                                                       │
└─────────────────────────────────────────────────────────────────────┘

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🎯 PERFORMANCE ANALYSIS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

┌─────────────────────────────────────────────────────────────────────┐
│ ACCURACY & CONFIDENCE                                                │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  Intent Accuracy:           92.3%  ↑ +2.1%  (vs last week)          │
│  Sentiment Accuracy:        89.7%  ↑ +1.5%  (vs last week)          │
│  High Confidence (>80%):    78%                                      │
│  Low Confidence (<60%):     8%                                       │
│                                                                       │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│ RESPONSE TIME METRICS                                                │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  Average Response Time:     1.2s                                     │
│  P50 (Median):             0.8s                                      │
│  P95:                      1.9s   ✓ (Target: <2s)                   │
│  P99:                      2.4s                                      │
│                                                                       │
└─────────────────────────────────────────────────────────────────────┘

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📚 LEARNING PROGRESS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

┌─────────────────────────────────────────────────────────────────────┐
│ CONTINUOUS LEARNING STATUS                                           │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  Patterns Learned (Total):         47 patterns                       │
│  New Patterns (This Week):         5 patterns                        │
│  MEMORY.md Updates:                12 updates                        │
│  Learning Velocity:                +8.3% accuracy improvement        │
│                                                                       │
└─────────────────────────────────────────────────────────────────────┘

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📉 TREND ANALYSIS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

┌─────────────────────────────────────────────────────────────────────┐
│ WEEK-OVER-WEEK CHANGES                                               │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  Escalation Rate:          ↓ -2.3%  (15.8% → 13.7%)                 │
│  Resolution Time:          ↓ -0.3s  (1.5s → 1.2s)                   │
│  Intent Accuracy:          ↑ +2.1%  (90.2% → 92.3%)                 │
│  Repeat Interactions:      ↓ -1.1%  (9.3% → 8.2%)                   │
│                                                                       │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│ 30-DAY TRAJECTORY                                                    │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  Week 1:  85.0% accuracy  │  18.2% escalation                        │
│  Week 2:  87.5% accuracy  │  16.8% escalation  ↗                    │
│  Week 3:  90.2% accuracy  │  15.8% escalation  ↗                    │
│  Week 4:  92.3% accuracy  │  13.7% escalation  ↗ Strong uptrend     │
│                                                                       │
└─────────────────────────────────────────────────────────────────────┘

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💡 INSIGHTS & RECOMMENDATIONS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✓ STRENGTHS
  • Escalation rate below target (<15%)
  • Strong learning velocity (+8.3% improvement)
  • Response time within SLA (<2s P95)
  • High confidence rate improving (78%)

⚠ AREAS FOR IMPROVEMENT
  • Repeat interaction rate still at 8.2% (target: <5%)
  • Low confidence cases need review (8%)
  • Critical severity handling needs monitoring

📋 RECOMMENDED ACTIONS
  1. Continue weekly learning reviews
  2. Investigate repeat interaction patterns
  3. Add more training data for low-confidence cases
  4. Monitor critical severity escalation path

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🎯 TARGET COMPARISON
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Metric                    Current    Target     Status
  ────────────────────────────────────────────────────────────────
  Intent Accuracy           92.3%      >92%       ✓ ACHIEVED
  Sentiment Accuracy        89.7%      >88%       ✓ ACHIEVED
  Escalation Rate           13.7%      <15%       ✓ ACHIEVED
  Response Time P95         1.9s       <2s        ✓ ACHIEVED
  Escalation Precision      95.8%      >95%       ✓ ACHIEVED
  Parent Satisfaction       87%        >85%       ✓ ACHIEVED

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Report generated successfully.
Next report scheduled: [next date]
```

---

*Reports performance. Shows trends. Guides learning.*
