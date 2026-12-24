import sys
import os
import json
from anthropic import Anthropic
from test_cases import TEST_CASES
from held_out_cases import HELD_OUT_CASES

client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))


def build_prompt(subscriptions, monthly_income):
    return f"""You are analyzing someone's recurring subscriptions from their bank transaction data.

You have: the charge amount, billing cadence, how long they have been paying, and any
related transaction activity that might indicate whether the subscription is being used.
You do NOT have direct usage data. Do not pretend to know how often something is used.

Their monthly income is approximately ${monthly_income}.

Subscriptions:
{json.dumps(subscriptions, indent=2)}

For each subscription, decide KEEP, CUT, or ASK using these rules:

CUT — the evidence is clear: obvious redundancy with another service on this list, OR
related activity indicates it is not being used, OR the cost is disproportionate to
their income with nothing indicating value.

KEEP — the evidence is clear the other way: related activity supports usage, OR long
tenure at a low cost, OR no redundancy and a reasonable cost relative to income.

ASK — use this ONLY when BOTH are true: the cost is significant enough to matter, AND
the transaction data genuinely points neither way. Do not use ASK to avoid a decision
on cheap subscriptions.

IMPORTANT — absence of related activity is NOT always evidence of non-use. Some
subscription categories produce no transactions when used at all: learning and skill
development (courses, language apps, tutorials), meditation and wellness apps, online
gaming access services, and streaming. For these, no related spend is uninformative
rather than negative. If such a subscription costs enough to matter and there is no
signal in either direction, that is exactly the ASK case — ask the user whether they
are still using it, rather than concluding they are not.

SEASONAL USE — some subscriptions are used in cycles rather than continuously. A dormant
period is not evidence of abandonment when the related activity shows a repeating seasonal
pattern (winter sports, a sport's season, annual tax filing, holiday-specific services).
Before treating inactivity as non-use, check whether the activity clusters in a recurring
window. If it does, that is seasonal use, not abandonment.

Do not use ASK for an entire group of redundant services. If you identify redundancy,
you must decide which specific ones to CUT. Use tenure, cost, and recency as tiebreakers.

Respond with ONLY valid JSON in this exact format:
{{
  "recommendations": [
    {{"name": "...", "decision": "KEEP" or "CUT" or "ASK", "reason": "one sentence"}}
  ]
}}"""

def parse_recommendations(raw):
    start = raw.find("{")
    end = raw.rfind("}")
    try:
        return json.loads(raw[start:end + 1])["recommendations"]
    except (json.JSONDecodeError, KeyError):
        print(f"  PARSE FAILURE. Raw response:\n{raw}\n")
        return None



def get_recommendations(subscriptions, monthly_income, case_id):
    response = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=2000,
        messages=[
            {"role": "user", "content": build_prompt(subscriptions, monthly_income)}
        ]
    )
    raw = ""
    for block in response.content: 
        if block.type == "text":
            raw = block.text

    record = {"id": case_id, "stop_reason": response.stop_reason, "raw": raw}
    with open("raw_replies.jsonl", "a", encoding = "utf-8") as f:
        f.write(json.dumps(record) + "\n")

    if response.stop_reason != "end_turn":
        print(f"    STOPPED EARLY: {response.stop_reason}")
        return None

    return parse_recommendations(raw)


def run_evaluation(cases):
    total = 0
    correct = 0
    failures = []
    failed_cases = []

    for case in cases:
        recs = get_recommendations(case["subscriptions"], case["monthly_income"], case["id"])
       
        if recs is None:
            failed_cases.append(case["id"])
            continue

        by_name = {r["name"]: r for r in recs}

        print(f"\n{case['id']}  [{case['category']}]")

        for name, expected in case["expected"].items():
            total += 1
            actual_rec = by_name.get(name)
            actual = actual_rec["decision"] if actual_rec else "MISSING"
            reason = actual_rec["reason"] if actual_rec else ""

            if actual == expected:
                correct += 1
                print(f"  PASS  {name:24} {actual}")
            else:
                print(f"  FAIL  {name:24} expected {expected}, got {actual}")
                print(f"        model said: {reason}")
                failures.append({
                    "case": case["id"],
                    "category": case["category"],
                    "subscription": name,
                    "expected": expected,
                    "actual": actual,
                    "reason": reason,
                })

    print("\n" + "=" * 60)
    all_decisions = sum(len(c["expected"]) for c in cases)
    parsed = len(cases) - len(failed_cases)
    print(f"PARSED: {parsed}/{len(cases)} replies   failed: {failed_cases}")
    print(f"SCORE: {correct}/{total} = {correct/total*100:.1f}%  (on {total} of {all_decisions} decisions)")

    if failures:
        print("\nFAILURES BY CATEGORY:")
        by_category = {}
        for f in failures:
            by_category.setdefault(f["category"], []).append(f)
        for category, items in sorted(by_category.items()):
            print(f"  {category}: {len(items)}")
            for f in items:
                print(f"    {f['subscription']}: expected {f['expected']}, got {f['actual']}")


if __name__ == "__main__":
    if "held-out" in sys.argv:
        run_evaluation(HELD_OUT_CASES)
    else:
        run_evaluation(TEST_CASES)