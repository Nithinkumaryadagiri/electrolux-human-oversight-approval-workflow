from dataclasses import dataclass
from datetime import datetime, timedelta
import json

@dataclass
class Decision:
    case_id: str
    confidence: float   # 0 to 1
    impact: int         # 1 low to 5 high customer impact
    submitted_at: datetime
    reviewed_at: datetime = None
    reviewer: str = ""
    overridden: bool = False

    def validate(self):
        if not 0 <= self.confidence <= 1:
            raise ValueError("confidence must be 0 to 1")
        if not 1 <= self.impact <= 5:
            raise ValueError("impact must be 1 to 5")

def requires_human(decision, confidence_threshold=0.85):
    decision.validate()
    return decision.confidence < confidence_threshold or decision.impact >= 4

def sla_breached(decision, now, sla_hours=24):
    if not requires_human(decision):
        return False
    deadline = decision.submitted_at + timedelta(hours=sla_hours)
    return (decision.reviewed_at or now) > deadline

def audit_completeness(decisions):
    """Share of human reviewed cases with reviewer and timestamp recorded."""
    reviewed = [d for d in decisions if d.reviewed_at is not None]
    if not reviewed:
        return 0.0
    complete = sum(1 for d in reviewed if d.reviewer.strip())
    return round(complete / len(reviewed), 3)

def override_rate(decisions):
    reviewed = [d for d in decisions if d.reviewed_at is not None]
    if not reviewed:
        return 0.0
    return round(sum(1 for d in reviewed if d.overridden) / len(reviewed), 3)

if __name__ == "__main__":
    now = datetime(2027, 3, 2, 9, 0)
    demo = [Decision("C1", 0.95, 2, datetime(2027, 3, 1, 9, 0)),
            Decision("C2", 0.62, 3, datetime(2027, 3, 1, 8, 0),
                     datetime(2027, 3, 1, 15, 0), "reviewer.a", True),
            Decision("C3", 0.91, 5, datetime(2027, 2, 27, 9, 0))]
    print(json.dumps({"human_review": [d.case_id for d in demo if requires_human(d)],
                      "sla_breached": [d.case_id for d in demo if sla_breached(d, now)],
                      "audit_completeness": audit_completeness(demo),
                      "override_rate": override_rate(demo)}, indent=2))
