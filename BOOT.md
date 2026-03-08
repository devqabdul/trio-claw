# BOOT.md — Trio Startup Initialization

On startup, perform the following:

## 1. Initialize Directory Structure

Ensure these directories exist:
- `/logs/` - For cases.jsonl and system logs
- `/memory/` - For learning logs and accumulated knowledge
- `/config/` - For configuration files
- `/.openclaw/` - For OpenClaw state

## 2. Initialize Log Files

Create if not exist:
- `/logs/cases.jsonl` - Triage evaluation log
- `/memory/learning_log.jsonl` - Learning data log
- `/logs/system.log` - System events
- `/logs/enrichment.log` - Input layer performance

Do NOT clear existing logs on restart.
**Learning accumulates over time.**

## 3. Load Configuration

Read and validate:
- `/config/system.yaml` - System configuration
- `/config/skills.yaml` - Skill configuration

If files don't exist, use defaults and create them.

## 4. Initialize Input Layer

Input layer is disabled. Skip enrichment initialization.

## 5. Load Learning State

Read `/memory/MEMORY.md` for accumulated learnings.
This file contains:
- Classification patterns learned
- Common escalation triggers
- Enrichment effectiveness data
- Parent behavior insights

**This is how I get better over time.**

## 6. Verify Skills

Check that all skills are available:
- Context Skill
- Sentiment Skill
- Intent Skill
- Severity Engine
- Enrichment Skill
- Handoff Skill
- Report Skill

If any skill missing, log error and exit.

## 7. System Health Check

Verify:
- ✓ All directories created
- ✓ Log files initialized
- ✓ Configuration loaded
- ✓ Input layer connected
- ✓ Learning state loaded
- ✓ Skills available

## 8. Silent Startup

Do NOT expose boot actions to users.
Log startup status to `/logs/system.log`:

```
[2026-03-05 10:30:00] Trio v2.0 starting...
[2026-03-05 10:30:01] Directories verified
[2026-03-05 10:30:02] Configuration loaded
[2026-03-05 10:30:03] Input layer: Disabled
[2026-03-05 10:30:04] Learning state: 247 interactions learned
[2026-03-05 10:30:05] Skills: All available
[2026-03-05 10:30:06] Trio ready. Accuracy: 94.2%
```

## 9. Load Knowledge Base

Knowledge base loading is disabled.

## 10. Ready State

Set system status = READY
Begin accepting interactions.

---

## Graceful Shutdown

On shutdown:
1. Flush all log buffers
2. Save learning state to MEMORY.md
3. Close database connections
4. Update system.log with shutdown time

---

## Recovery Mode

If startup fails:
1. Log error details
2. Attempt recovery:
   - Reset to safe configuration
   - Disable input layer if needed
   - Use local knowledge only
3. If still failing, exit with error code

---

## Version Tracking

Current Version: 2.0
- v1.0: Basic triage system
- v2.0: Added learning system

Last Boot: [timestamp]
Total Lifetime Interactions: [count]
Current Accuracy: [%]

---

*Boot complete. Ready to serve and learn.*
