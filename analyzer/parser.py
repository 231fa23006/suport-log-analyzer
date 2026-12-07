import re
from dataclasses import dataclass

LINE = re.compile(
    r"(?P<ts>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) (?P<level>\w+)\s+(?P<service>\S+) "
    r"(?P<message>.*?) id=(?P<id>\d+) status=(?P<status>\d+) latency=(?P<latency>\d+)ms")

@dataclass
class Entry:
    ts: str
    level: str
    service: str
    message: str
    req_id: int
    status: int
    latency_ms: int

def parse_line(line: str):
    m = LINE.search(line)
    if not m:
        return None
    return Entry(m["ts"], m["level"], m["service"], m["message"].strip(),
                 int(m["id"]), int(m["status"]), int(m["latency"]))

def parse_file(path: str):
    with open(path, encoding="utf-8") as f:
        return [e for e in (parse_line(l) for l in f) if e]
