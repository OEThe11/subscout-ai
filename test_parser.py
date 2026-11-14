from evaluate import parse_recommendations

def test_valid_json_returns_list():
    raw = '{"recommendations": [{"name":"Microsoft Office", "decision": "CUT", "reason": "Huge blackout yesterday. No trust in service anymore" }]}'
    result = parse_recommendations(raw)
    assert result[0]["name"] == "Microsoft Office"


def test_broken_json_returns_empty():
    raw = '{"recommendations": [{"name":"Microsft Office", "decision": "CUT", "reason": "Its Anoying }]}'
    result = parse_recommendations(raw)
    assert result == []


def test_missing_key_returns_empty():
    raw = '{"subscriptions": [{"name":"Fairlife", "decision": "KEEP", "reason": "High, Quality Protein Drink" }]}'
    result = parse_recommendations(raw)
    assert result == []