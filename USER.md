# USER.md — Interacting with Trio

**Welcome! This guide explains how to interact with Trio.**

---

## Quick Start

Simply send your support query, and Trio will:
1. Understand your issue
2. Access relevant knowledge
3. Provide a helpful response
4. Escalate to humans if needed

**Example:**
```
You: My EMI payment failed again
Trio: I found information about EMI auto-debit failures...
     [Provides solution with sources]
```

---

## Commands

### Normal Usage
Just send your message. No special commands needed.

```
My account is locked
```

### Debug Mode
Prefix with `#debug` to see how Trio analyzed your message:

```
#debug My account is locked
```

**Returns:**
- Normal response
- Intent classified
- Sentiment detected
- Severity assessed
- Sources used

### Report Mode
View Trio's performance statistics:

```
#report
```

**Shows:**
- Total interactions
- Intent distribution
- Escalation rates
- Enrichment usage
- Key metrics

### Learning Mode
See what Trio learned this week:

```
#learn
```

**Shows:**
- Patterns discovered
- Accuracy improvements
- Knowledge gaps identified
- Proposed rule changes

---

## What Trio Understands

### Intent Categories

**1. Informational**
- Questions about how things work
- Status checks
- "How do I..."
- "Where can I..."
- "When will..."

**2. Complaint**
- Something isn't working
- Errors or failures
- Service issues
- Billing disputes

**3. Hardship**
- Financial difficulties
- Job loss
- Medical emergencies
- Request for relief

**4. Confusion**
- Don't understand something
- Unclear process
- Conflicting information
- Need clarification

**5. Feature Request**
- Suggestions for improvement
- "It would be better if..."
- Requests for new features

---

## What to Expect

### If Your Issue is Clear
Trio will:
- Classify your intent
- Search for relevant information
- Provide a solution with sources
- Ask one clarifying question if needed

### If Your Issue is Complex
Trio will:
- Break down the problem
- Search multiple knowledge sources
- Provide step-by-step guidance
- Escalate to human if too complex

### If Your Issue is Urgent
Trio will:
- Detect urgency signals
- Prioritize appropriately
- Escalate immediately if critical
- Provide interim guidance

### If Your Issue Needs Human Help
Trio will:
- Explain what's being escalated
- Provide expected timeline
- Package full context for agent
- Give you a reference number

---

## Response Format

### Standard Response
```
[Acknowledgment if needed]

[Clear explanation of issue]

[Actionable next steps]

[Sources/documentation links]

[Optional clarifying question]
```

### With Knowledge Enrichment
```
I found information about this in our help documentation.

[Solution explanation]

Steps to resolve:
1. [Step one]
2. [Step two]
3. [Step three]

Reference: [Documentation Link]

[Follow-up question if needed]
```

### Escalation Response
```
[Acknowledgment of issue severity]

I'm going to make sure this gets reviewed immediately.

What I'm passing along:
- [Issue summary]
- [Context from our conversation]
- [Priority level]

You should receive an update within [timeframe].

Reference ID: [ID]
```

---

## Tips for Best Results

### Be Specific
❌ "Payment problem"
✅ "My EMI auto-debit failed with error code 402"

### Provide Context
❌ "It's not working"
✅ "I've tried to log in 3 times but keep getting locked out"

### One Issue at a Time
❌ "My payment failed and I can't log in and where's my receipt"
✅ "My payment failed yesterday" (then ask about login separately)

### Include Error Messages
❌ "Got an error"
✅ "Error message: 'Insufficient balance' but I have funds"

### Mention if it's Urgent
❌ [no urgency indication]
✅ "This is urgent - payment deadline is today"

---

## What Trio Does Behind the Scenes

### 1. Understands You
- Reads your message
- Detects tone and emotion
- Identifies what you need

### 2. Enriches Context
- Checks knowledge base
- Searches web if needed
- Scrapes documentation
- Finds authoritative sources

### 3. Makes a Decision
- Classifies intent
- Assesses severity
- Determines if human needed
- Calculates priority

### 4. Responds Intelligently
- Matches your tone
- Provides relevant solution
- Cites sources
- Asks for clarification if needed

### 5. Learns
- Logs the interaction
- Identifies patterns
- Updates knowledge
- Gets better next time

---

## Privacy & Data

### What Trio Logs
- Your message content
- Classification results
- Sentiment detected
- Sources used
- Resolution outcome

### What Trio Doesn't Log
- Personal identifiable information (masked)
- Payment details
- Passwords or credentials
- Sensitive health information

### How Long Data is Kept
- Active logs: 90 days
- Learning data: 1 year (anonymized)
- Patterns: Indefinitely (de-identified)

---

## Escalation Criteria

Trio escalates to human when:

### Always Escalate
- Critical severity + high urgency
- Financial hardship cases
- Legal or regulatory issues
- Health and safety concerns
- Abusive situations

### Sometimes Escalate
- High severity complaints
- Repeat issues (3rd time)
- Parent very frustrated/angry
- Complex multi-issue cases
- Trio confidence < 50%

### Rarely Escalate
- First-time informational queries
- Confusion (Trio explains first)
- Feature requests
- Low severity issues
- Known problems with documented solutions

---

## Feedback

### How to Give Feedback

**Direct Feedback:**
```
You: [Your interaction]
Trio: [Response]
You: That was helpful, thanks!
```
or
```
You: That didn't answer my question
```

**Rating (if supported):**
👍 Helpful
👎 Not helpful

**Detailed Feedback:**
```
You: #feedback That enrichment source was outdated
```

### What Happens with Feedback
- Logged to learning system
- Reviewed in weekly learning
- Patterns identified
- MEMORY.md updated
- Trio improves

---

## Troubleshooting

### "Trio seems stuck"
- Wait a few seconds (searching sources)
- If >10s, there may be an issue
- Try again or escalate

### "Trio misunderstood me"
- Rephrase more clearly
- Add more context
- Use `#debug` to see how it classified
- Provide corrective feedback

### "Trio cited wrong information"
- Report with `#feedback [details]`
- This helps identify knowledge gaps
- Source will be reviewed
- Knowledge base updated

### "Trio didn't escalate but should have"
- Say "I need human help"
- Trio will escalate immediately
- Escalation thresholds are learning

### "Trio escalated but I didn't need it"
- Provide feedback
- Helps tune escalation rules
- Trio learns what's actually urgent

---

## Common Questions

### How fast is Trio?
- Simple queries: <1s
- With enrichment: 2-5s
- Complex searches: 5-10s

### Can Trio access my account?
- No, Trio is read-only for support triage
- Human agents handle account changes

### Does Trio replace human support?
- No, Trio assists and routes
- Humans handle complex/sensitive cases
- Trio gets better at routing over time

### How does Trio improve?
- Learns from every interaction
- Weekly pattern reviews
- Monthly rule updates
- No model retraining needed

### Can I talk to a human directly?
- Yes, say "I want to speak to a human"
- Trio will escalate immediately
- Context will be passed along

---

## Examples

### Example 1: Informational Query
```
You: How do I download my loan statement?

Trio: You can download your loan statement from your account dashboard.

Steps:
1. Log in to your account
2. Go to "Documents" section
3. Click "Loan Statement"
4. Select the month and download

Reference: [Account Guide](link)

Is there a specific month you're looking for?
```

### Example 2: Complaint
```
You: My payment failed again, this is the third time!

Trio: I understand your frustration. I've found information about recurring payment failures.

Common causes:
1. Bank requires one-time authorization for auto-debit
2. Daily transaction limit reached
3. Temporary holds on account

I'm going to escalate this for immediate review since it's a repeat issue.

In the meantime, you can try:
- Manual payment via net banking
- Contact your bank to authorize auto-debit

Reference: [EMI Troubleshooting](link)

Reference ID: #T2026-0312
Expected response: Within 2 hours
```

### Example 3: Confusion
```
You: I don't understand why my EMI increased

Trio: Let me clarify how EMI adjustments work.

EMIs can change due to:
1. Interest rate revision (if floating rate)
2. Prepayment adjustments
3. Late payment penalties

Based on our loan terms documentation, floating rate loans are revised quarterly based on the benchmark rate.

Reference: [Loan Terms Guide](link)

Did you make any prepayments recently, or has this changed without any prepayment?
```

---

## Advanced Usage

### Testing Trio's Learning
```
Week 1: Ask about EMI failures
Week 2: Ask again in different words
Week 3: See if Trio improved recognition
```

### Reporting Patterns
```
#feedback I noticed that "payment bounced" and "payment failed" mean the same thing
```

### Knowledge Gap Reports
```
#feedback There's no documentation about weekend payment processing times
```

---

**Trio is here to help. Ask anything, provide feedback, help it learn!**

*Remember: Trio gets better every week through your interactions and feedback.*
