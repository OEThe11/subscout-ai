from evaluate import parse_recommendations

def test_valid_json_returns_list():
    expected = [{"name":"Microsoft Office", "decision": "CUT", "reason": "Huge blackout yesterday. No trust in service anymore" }]
    raw = '{"recommendations": [{"name":"Microsoft Office", "decision": "CUT", "reason": "Huge blackout yesterday. No trust in service anymore" }]}'
    result = parse_recommendations(raw)
    assert result == expected


def test_broken_json_returns_none():
    raw = '{"recommendations": [{"name":"Microsft Office", "decision": "CUT", "reason": "Its Anoying }]}'
    result = parse_recommendations(raw)
    assert result is None


def test_missing_key_returns_none():
    raw = '{"subscriptions": [{"name":"Fairlife", "decision": "KEEP", "reason": "High, Quality Protein Drink" }]}'
    result = parse_recommendations(raw)
    assert result is None


def test_fenced_json_is_parsed():
    raw = '```json\n{"recommendations": [{"name": "Netflix", "verdict": "KEEP"}]}\n```'
    assert parse_recommendations(raw) == [{"name": "Netflix", "verdict": "KEEP"}]


def test_no_braces_returns_none():
    raw = "Sorry, I can't help with that."
    result = parse_recommendations(raw)
    assert result is None