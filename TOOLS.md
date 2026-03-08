# TOOLS.md — Trio Available Tools & APIs

## OVERVIEW

These are the tools and APIs available to Trio for performing triage tasks.

---

## 1. SKILLS (Internal)

### Context Analyzer
- **Input:** user_id, message, history
- **Output:** context data (first_interaction, repeat_flag, etc.)

### Sentiment Detector
- **Input:** message, context
- **Output:** tone, intensity, urgency_score

### Intent Classifier
- **Input:** message, context, enriched_data
- **Output:** intent category, confidence, subtype

### Severity Engine
- **Input:** intent, tone, intensity, context
- **Output:** severity, escalation_required, priority_score

### Enrichment Skill
- **Status:** DISABLED
- **Note:** Enrichment has been removed from the system

### Handoff Generator
- **Input:** all triage data
- **Output:** structured handoff payload

### Report Generator
- **Input:** log files
- **Output:** formatted report

---

## 2. LOGGING SYSTEM

### Cases Log
- **Path:** `/logs/cases.jsonl`
- **Format:** JSONL (one JSON per line)
- **Fields:** timestamp, intent, severity, priority, escalation, etc.

### Learning Log
- **Path:** `/memory/learning_log.jsonl`
- **Format:** JSONL
- **Fields:** interaction_id, confidence, feedback, patterns, etc.

### System Log
- **Path:** `/logs/system.log`
- **Format:** Plain text with timestamps
- **Purpose:** System events, errors, warnings

---

## 3. CONFIGURATION FILES

### system.yaml
- System-wide settings
- Feature flags
- Performance tuning

### input_layer.yaml
- Enrichment disabled

### skills.yaml
- Skill-specific configuration
- Thresholds
- Weights
- Timeouts

---

## 4. EXTERNAL INTEGRATIONS (Future)

### CRM (Salesforce)
- Sync parent data
- Update interaction history
- Track sentiment scores

### Ticketing (Zendesk)
- Auto-create tickets on escalation
- Priority mapping
- Status tracking

### Notifications (Twilio)
- Email notifications
- SMS alerts
- Push notifications

### Analytics (Segment)
- Event tracking
- Funnel analysis
- User journeys

---

## TOOL PERFORMANCE TARGETS

| Tool | Target Latency | Timeout | Success Rate |
|------|----------------|---------|--------------|
| Skills | <500ms | 2s | >99.9% |

---

*Tools enable me. Learning improves me.*
