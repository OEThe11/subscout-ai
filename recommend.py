import os
import json
from anthropic import Anthropic

client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

# --- 1. CONTEXT: hardcoded for now, comes from Plaid later ---
subscriptions = [
    {"name": "Netflix",        "amount": 15.49, "cadence": "monthly", "months_active": 26},
    {"name": "Hulu",           "amount": 17.99, "cadence": "monthly", "months_active": 14},
    {"name": "Max",            "amount": 16.99, "cadence": "monthly", "months_active": 8},
    {"name": "Spotify",        "amount": 11.99, "cadence": "monthly", "months_active": 41},
    {"name": "Equinox Gym",    "amount": 62.00, "cadence": "monthly", "months_active": 19},
    {"name": "Adobe CC",       "amount": 54.99, "cadence": "monthly", "months_active": 11},
    {"name": "HelloFresh",     "amount": 79.96, "cadence": "monthly", "months_active": 6},
    {"name": "NYT",            "amount": 4.00,  "cadence": "monthly", "months_active": 33},
    {"name": "iCloud 2TB",     "amount": 9.99,  "cadence": "monthly", "months_active": 48},
    {"name": "Peloton App",    "amount": 12.99, "cadence": "monthly", "months_active": 22},
]

monthly_income = 4200

# --- 2. PROMPT ---
prompt = f"""You are analyzing someone's recurring subscriptions to advise which to keep and which to cancel.

Their monthly income is approximately ${monthly_income}.

Subscriptions:
{json.dumps(subscriptions, indent=2)}

For each subscription, decide KEEP or CUT. Consider cost relative to their income,
redundancy between similar services, and how long they've been paying.

Respond with ONLY valid JSON in this exact format, no other text:
{{
  "recommendations": [
    {{"name": "...", "decision": "KEEP" or "CUT", "reason": "one sentence"}}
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