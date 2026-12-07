"""Rule-based triage: user error vs config vs code error vs integration/product issue."""
from analyzer.parser import Entry

def classify(e: Entry) -> str:
    if e.status in (401, 403):
        return "config/user error (auth)"
    if e.status in (400, 404, 422):
        return "user error (bad request)"
    if e.status == 504 or "timeout" in e.message.lower():
        return "integration issue (timeout)"
    if e.status >= 500 and "exception" in e.message.lower():
        return "code error / possible product defect"
    if e.status >= 500:
        return "server error (investigate)"
    if e.latency_ms > 3000:
        return "performance issue (slow)"
    return "ok"
