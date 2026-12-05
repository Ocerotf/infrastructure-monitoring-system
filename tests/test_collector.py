from monitor.collector import collect

def test_collector_returns_expected_fields():
    result = collect()
    assert {"timestamp", "hostname", "cpu", "memory", "disk"} <= result.keys()
    assert 0 <= result["cpu"] <= 100
    assert 0 <= result["memory"] <= 100
