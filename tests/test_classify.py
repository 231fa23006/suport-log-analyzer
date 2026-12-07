from analyzer.parser import parse_line
from analyzer.classify import classify

def test_timeout_is_integration():
    e = parse_line("2026-12-01 10:00:05 ERROR payment-gw Timeout calling provider id=1 status=504 latency=30000ms")
    assert "integration" in classify(e)

def test_401_is_auth():
    e = parse_line("2026-12-01 10:00:09 ERROR claims-api Invalid token id=2 status=401 latency=15ms")
    assert "auth" in classify(e)
