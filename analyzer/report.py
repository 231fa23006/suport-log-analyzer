import sqlite3
from collections import Counter
from analyzer.parser import parse_file
from analyzer.classify import classify

def load_db(entries, db=":memory:"):
    con = sqlite3.connect(db)
    con.execute("""CREATE TABLE IF NOT EXISTS logs(
        ts TEXT, level TEXT, service TEXT, message TEXT,
        req_id INT, status INT, latency_ms INT, category TEXT)""")
    con.executemany("INSERT INTO logs VALUES (?,?,?,?,?,?,?,?)",
        [(e.ts, e.level, e.service, e.message, e.req_id, e.status, e.latency_ms, classify(e))
         for e in entries])
    con.commit()
    return con

def build_report(path: str) -> str:
    entries = parse_file(path)
    con = load_db(entries)
    out = [f"Total log entries parsed: {len(entries)}\n", "Errors by service:"]
    for svc, n in con.execute(
            "SELECT service, COUNT(*) FROM logs WHERE level='ERROR' GROUP BY service ORDER BY 2 DESC"):
        out.append(f"  {svc}: {n}")
    out.append("\nIssue categories:")
    for cat, n in Counter(e for (e,) in con.execute(
            "SELECT category FROM logs WHERE category!='ok'")).most_common():
        out.append(f"  {cat}: {n}")
    out.append("\nSlowest requests:")
    for row in con.execute("SELECT service, req_id, latency_ms FROM logs ORDER BY latency_ms DESC LIMIT 3"):
        out.append(f"  {row[0]} id={row[1]} {row[2]}ms")
    return "\n".join(out)
