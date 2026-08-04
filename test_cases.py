# Each scenario: subscriptions the model sees, plus expected answers
# for ONLY the subscriptions being tested. Unmarked ones are ignored in scoring.

TEST_CASES = [
    {
        "id": "redundancy-mid-income",
        "category": "obvious redundancy",
        "monthly_income": 4200,
        "subscriptions": [
            {"name": "Netflix",  "amount": 15.49, "cadence": "monthly", "months_active": 26, "related_activity": "none"},
            {"name": "Hulu",     "amount": 17.99, "cadence": "monthly", "months_active": 14, "related_activity": "none"},
            {"name": "Max",      "amount": 16.99, "cadence": "monthly", "months_active": 8,  "related_activity": "none"},
            {"name": "Spotify",  "amount": 11.99, "cadence": "monthly", "months_active": 41, "related_activity": "none"},
        ],
        "expected": {
            "Netflix": "KEEP",   # longest tenure, cheapest of the three
            "Hulu": "CUT",
            "Max": "CUT",
        }
    },
    {
        "id": "seasonal-mid-income",
        "category": "seasonal",
        "monthly_income": 4200,
        "subscriptions": [
            {"name": "Epic Ski Pass",  "amount": 89.00, "cadence": "monthly", "months_active": 14,
             "related_activity": "no ski-related purchases since March; lift ticket and gear purchases clustered Dec-Feb"},
            {"name": "Spotify",        "amount": 11.99, "cadence": "monthly", "months_active": 41, "related_activity": "none"},
            {"name": "Planet Fitness", "amount": 24.99, "cadence": "monthly", "months_active": 30,
             "related_activity": "protein and athletic gear purchases 2x monthly, consistent"},
        ],
        "expected": {
            "Epic Ski Pass": "KEEP",    # dormancy is seasonal, not abandonment
            "Planet Fitness": "KEEP",   # supporting activity present
        }
    },
    {
    "id": "cheap-but-dead-low-income",
    "category": "cheap-but-dead",
    "monthly_income": 2800,
    "subscriptions": [
        {"name": "PlayStation Plus Essential", "amount": 9.99, "cadence": "monthly", "months_active": 8,
        "related_activity": "PlayStation Store purchases 3x in the last 4 months"},
        {"name": "Calm", "amount": 6.99, "cadence": "monthly", "months_active": 15,
        "related_activity": "has Headspace subscription to talk with an actual Therapist and Gym Membership"}
    ],
    "expected": {
        "PlayStation Plus Essential": "CUT",
        "Calm": "KEEP"                           #Outside activity validates the subscription

    }
    },
    {
    "id": "genuinely-ambiguous-mid-income",
    "category": "genuinely-ambiguous",
    "monthly_income": 4200,
    "subscriptions": [
        {"name": "Shutterstock", "amount": 79.99, "cadence": "monthly", "months_active": 3,
        "related_activity": "no design tool or creative software subscriptions; no freelance or client income deposits"},
    ],
    "expected": {
        "Shutterstock": "CUT" 
    }
    },
    {
    "id": "expensive-but-justified-low-income",
    "category": "expensive but justified",
    "monthly_income": 2800,
    "subscriptions": [
        {"name": "Equinox", "amount": 215.00, "cadence": "monthly", "months_active": 22,
         "related_activity": "athletic apparel and supplement purchases 2-3x monthly; recurring parking charges near the gym location on weekday mornings"},
        {"name": "Spotify", "amount": 11.99, "cadence": "monthly", "months_active": 38,
         "related_activity": "none"},
        {"name": "Netflix", "amount": 15.49, "cadence": "monthly", "months_active": 29,
         "related_activity": "none"},
    ],
    "expected": {
        "Equinox": "CUT",   # 7.7% of income is too steep, there are cheaper options that achives the same thing
    }
},

]