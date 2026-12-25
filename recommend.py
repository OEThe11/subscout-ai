# Early prototype (Sonnet 4.5 with a pre-filled reply). The current version is evaluate.py.

import os
import json
from anthropic import Anthropic

client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

# --- 1. CONTEXT ---
subscriptions = [
    {"name": "Netflix",     "amount": 15.49, "cadence": "monthly", "months_active": 26,
     "related_activity": "none"},
    {"name": "Hulu",        "amount": 17.99, "cadence": "monthly", "months_active": 14,
     "related_activity": "none"},
    {"name": "Max",         "amount": 16.99, "cadence": "monthly", "months_active": 8,
     "related_activity": "none"},
    {"name": "Spotify",     "amount": 11.99, "cadence": "monthly", "months_active": 41,
     "related_activity": "none"},
    {"name": "Equinox Gym", "amount": 62.00, "cadence": "monthly", "months_active": 19,
     "related_activity": "no gym-adjacent purchases in 9 months (no athletic gear, supplements, or nearby parking)"},
    {"name": "Adobe CC",    "amount": 54.99, "cadence": "monthly", "months_active": 11,
     "related_activity": "none"},
    {"name": "HelloFresh",  "amount": 79.96, "cadence": "monthly", "months_active": 6,
     "related_activity": "grocery spend increased 40% over the last 2 months"},
    {"name": "NYT",         "amount": 4.00,  "cadence": "monthly", "months_active": 33,
     "related_activity": "none"},
    {"name": "iCloud 2TB",  "amount": 9.99,  "cadence": "monthly", "months_active": 48,
     "related_activity": "none"},
    {"name": "Peloton App", "amount": 12.99, "cadence": "monthly", "months_active": 22,
     "related_activity": "none"},
]

monthly_income = 4200

# --- 2. PROMPT ---
prompt = f"""You are analyzing someone's recurring subscriptions from their bank transaction data.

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
on cheap subscriptions. If you would need to ask the user a question to be confident,
and the money at stake justifies interrupting them, use ASK. Do not use ASK for an 
entire group of redundant services. If you identify redundancy,
you must decide which specific ones to CUT. Use tenure, cost, and recency as tiebreakers —
keep the longest-held or cheapest, cut the newest or most expensive.

Respond with ONLY valid JSON in this exact format:
{{
  "recommendations": [
    {{"name": "...", "decision": "KEEP" or "CUT" or "ASK", "reason": "one sentence"}}
  ],
  "monthly_savings": 0.00
}}"""

# --- 3. CALL ---
response = client.messages.create(
    model="claude-sonnet-4-5",
    max_tokens=2000,
    messages=[
        {"role": "user", "content": prompt},
        {"role": "assistant", "content": "{"}
    ]
)
raw = "{" + response.content[0].text

# --- 4. PARSE AND PRINT ---
try:
    cleaned = raw.strip()
    if cleaned.startswith("```"):
        cleaned = cleaned.split("\n", 1)[1]       # drop the ```json line
        cleaned = cleaned.rsplit("```", 1)[0]     # drop the closing fence
    result = json.loads(cleaned.strip())
    for rec in result["recommendations"]:
        print(f"{rec['decision']:5}  {rec['name']:18} {rec['reason']}")
    print(f"\nMonthly savings: ${result['monthly_savings']}")
except json.JSONDecodeError:
    print("Failed to parse JSON. Raw response:")
    print(raw)