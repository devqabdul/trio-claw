#!/usr/bin/env python3
"""
Log Interaction Script - Trio v2.0

This script logs triage interactions to cases.jsonl and learning_log.jsonl
Use this to manually log interactions or integrate with your chat platform.

Usage:
    python scripts/log_interaction.py
"""

import json
import os
from datetime import datetime
import uuid

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CASES_LOG = os.path.join(BASE_DIR, "logs", "cases.jsonl")
LEARNING_LOG = os.path.join(BASE_DIR, "memory", "learning_log.jsonl")

def ensure_directories():
    """Ensure log directories exist"""
    os.makedirs(os.path.dirname(CASES_LOG), exist_ok=True)
    os.makedirs(os.path.dirname(LEARNING_LOG), exist_ok=True)

def log_case(
    intent: str,
    subtype: str,
    severity: str,
    priority: int,
    escalation: bool,
    repeat: bool,
    tone: str = None,
    intensity: int = None
):
    """
    Log a case to cases.jsonl

    Args:
        intent: Primary intent (informational, complaint, hardship, confusion, feature_request)
        subtype: Short description (max 6 words)
        severity: Severity level (low, medium, high, critical)
        priority: Priority score (0-100)
        escalation: Whether escalation was triggered
        repeat: Whether this is a repeat interaction
        tone: Detected tone (optional)
        intensity: Intensity score 0-100 (optional)
    """
    ensure_directories()

    case_entry = {
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "intent": intent,
        "subtype": subtype,
        "severity": severity,
        "priority": priority,
        "escalation": escalation,
        "repeat": repeat
    }

    if tone:
        case_entry["tone"] = tone
    if intensity is not None:
        case_entry["intensity"] = intensity

    # Append to cases.jsonl
    with open(CASES_LOG, "a") as f:
        f.write(json.dumps(case_entry) + "\n")

    print(f"✓ Logged case: {intent} ({severity}) - Priority {priority}")

def log_learning(
    intent_classified: str,
    intent_confidence: float,
    sentiment_detected: str,
    escalation_triggered: bool,
    resolution_attempted: bool,
    patterns_observed: list = None,
    parent_feedback: str = None,
    improvement_notes: str = ""
):
    """
    Log learning data to learning_log.jsonl

    Args:
        intent_classified: Classified intent
        intent_confidence: Confidence score (0.0-1.0)
        sentiment_detected: Detected sentiment
        escalation_triggered: Whether escalation occurred
        resolution_attempted: Whether resolution was attempted
        patterns_observed: List of patterns observed
        parent_feedback: User feedback if provided
        improvement_notes: Notes for improvement
    """
    ensure_directories()

    learning_entry = {
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "interaction_id": f"int_{uuid.uuid4().hex[:8]}",
        "intent_classified": intent_classified,
        "intent_confidence": intent_confidence,
        "sentiment_detected": sentiment_detected,
        "escalation_triggered": escalation_triggered,
        "resolution_attempted": resolution_attempted,
        "parent_feedback": parent_feedback,
        "patterns_observed": patterns_observed or [],
        "improvement_notes": improvement_notes
    }

    # Append to learning_log.jsonl
    with open(LEARNING_LOG, "a") as f:
        f.write(json.dumps(learning_entry) + "\n")

    print(f"✓ Logged learning: {intent_classified} (confidence: {intent_confidence:.2f})")

def log_interaction_full(
    # Message details
    message: str,
    user_id: str,

    # Classification results
    intent: str,
    intent_confidence: float,
    subtype: str,

    # Sentiment results
    tone: str,
    intensity: int,

    # Severity results
    severity: str,
    priority: int,
    escalation: bool,

    # Context
    repeat: bool,

    # Outcome
    resolution_attempted: bool,
    patterns_observed: list = None,
    parent_feedback: str = None,
    improvement_notes: str = ""
):
    """
    Log complete interaction to both files

    This is the main function to use when logging a full interaction.
    """
    # Log to cases.jsonl
    log_case(
        intent=intent,
        subtype=subtype,
        severity=severity,
        priority=priority,
        escalation=escalation,
        repeat=repeat,
        tone=tone,
        intensity=intensity
    )

    # Log to learning_log.jsonl
    log_learning(
        intent_classified=intent,
        intent_confidence=intent_confidence,
        sentiment_detected=tone,
        escalation_triggered=escalation,
        resolution_attempted=resolution_attempted,
        patterns_observed=patterns_observed,
        parent_feedback=parent_feedback,
        improvement_notes=improvement_notes
    )

    print(f"\n✓ Full interaction logged for user {user_id}")
    print(f"  Message preview: {message[:50]}...")

# Example usage
if __name__ == "__main__":
    print("=" * 70)
    print("Trio Interaction Logger")
    print("=" * 70)
    print()

    # Example: Log a complaint about payment failure
    log_interaction_full(
        message="My EMI payment failed again! This is the third time.",
        user_id="user_123",
        intent="complaint",
        intent_confidence=0.94,
        subtype="payment_failure",
        tone="frustrated",
        intensity=70,
        severity="high",
        priority=75,
        escalation=True,
        repeat=True,
        resolution_attempted=False,
        patterns_observed=["payment + failed + again", "repeat contact 3x"],
        improvement_notes="High confidence, correctly escalated due to repeat issue"
    )

    print()
    print("=" * 70)
    print("Log files updated successfully!")
    print(f"Cases log: {CASES_LOG}")
    print(f"Learning log: {LEARNING_LOG}")
    print("=" * 70)
