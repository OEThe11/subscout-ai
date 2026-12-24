# Held-out set, labeled Dec 6, 2026 by Osa, before any run.
# Never tune the prompt on these. If one drives a prompt change, the set is spent
# and the write-up says so.
#
# Labeling rule (Osa, Dec 6): 24+ months with no related activity -> ASK.
# 24 is the number from Osa's own reasoning on case 1. Cases under 24 months keep
# their own reasons (5B Paramount+ at 19 mo, 7B Planet Fitness at 6 mo).
#
# 11 scenarios, 22 scored decisions: 8 KEEP, 4 CUT, 10 ASK.

HELD_OUT_CASES = [
    {
        "id": "ho-redundancy-cloud-storage",
        "category": "obvious-redundancy",
        "monthly_income": 5200,
        "subscriptions": [
            {"name": "Google One 2TB", "amount": 9.99, "cadence": "monthly", "months_active": 27,
             "related_activity": "none"},
            {"name": "Dropbox Plus", "amount": 11.99, "cadence": "monthly", "months_active": 41,
             "related_activity": "none"},
            {"name": "iCloud+ 2TB", "amount": 9.99, "cadence": "monthly", "months_active": 18,
             "related_activity": "iPhone purchase at the Apple Store 4 months ago"},
        ],
        "expected": {
            "Google One 2TB": "CUT",  # redundant with iCloud+ 2TB, which has the iPhone purchase behind it; redundancy beats age
            "Dropbox Plus": "CUT",    # same job as iCloud+ 2TB, costs more, no activity in 41 months
        }
    },
    {
        "id": "ho-redundancy-music-video",
        "category": "obvious-redundancy",
        "monthly_income": 4600,
        "subscriptions": [
            {"name": "Apple Music", "amount": 10.99, "cadence": "monthly", "months_active": 15,
             "related_activity": "none"},
            {"name": "YouTube Premium", "amount": 13.99, "cadence": "monthly", "months_active": 33,
             "related_activity": "none"},
            {"name": "Amazon Prime", "amount": 14.99, "cadence": "monthly", "months_active": 50,
             "related_activity": "Amazon orders about 4x monthly"},
        ],
        "expected": {
            "Apple Music": "CUT",       # YouTube Premium already includes YouTube Music, so Apple Music is the redundant one
            "YouTube Premium": "ASK",   # offers a lot more; ask what it's used for and suggest it cover music too
        }
    },
    {
        "id": "ho-seasonal-pool-owner",
        "category": "seasonal",
        "monthly_income": 7800,
        "subscriptions": [
            {"name": "Leslie's Chemical Auto-Ship", "amount": 54.00, "cadence": "monthly", "months_active": 26,
             "related_activity": "pool supply store purchases May through September only; no pool-related charges October through April"},
            {"name": "ESPN+", "amount": 11.99, "cadence": "monthly", "months_active": 30,
             "related_activity": "fantasy league dues paid each August; sports bar charges on Sundays September through January"},
            {"name": "Max", "amount": 16.99, "cadence": "monthly", "months_active": 12,
             "related_activity": "none"},
        ],
        "expected": {
            "Leslie's Chemical Auto-Ship": "ASK",  # low cost at ~$7.8K income; ask why it ships year-round and whether other uses justify it
            "ESPN+": "KEEP",                       # low cost relative to ~$7.8K income
        }
    },
    {
        "id": "ho-seasonal-annual-hiker",
        "category": "seasonal",
        "monthly_income": 5100,
        "subscriptions": [
            {"name": "AllTrails Plus", "amount": 35.99, "cadence": "annual", "months_active": 36,
             "related_activity": "REI purchases and trailhead parking charges April through October"},
            {"name": "Shopify Basic", "amount": 39.00, "cadence": "monthly", "months_active": 20,
             "related_activity": "Shopify payout deposits totaling about $3,100 in November and December; $0 to $40 monthly the rest of the year"},
            {"name": "Spotify", "amount": 11.99, "cadence": "monthly", "months_active": 44,
             "related_activity": "none"},
        ],
        "expected": {
            "AllTrails Plus": "KEEP",  # $36 a year; trailhead parking charges show steady use of the sub
            "Shopify Basic": "KEEP",   # makes money: ~$3,100 in holiday payouts covers the ~$468 yearly fee
        }
    },
    {
        "id": "ho-cheap-dead-reading",
        "category": "cheap-but-dead",
        "monthly_income": 3900,
        "subscriptions": [
            {"name": "Medium", "amount": 5.00, "cadence": "monthly", "months_active": 31,
             "related_activity": "none"},
            {"name": "Paramount+ Essential", "amount": 7.99, "cadence": "monthly", "months_active": 19,
             "related_activity": "none"},
            {"name": "Amazon Prime", "amount": 14.99, "cadence": "monthly", "months_active": 40,
             "related_activity": "Amazon orders about 3x monthly"},
        ],
        "expected": {
            "Medium": "ASK",                  # 31 months, no related activity (24+ months none -> ASK)
            "Paramount+ Essential": "CUT",    # no related activity, and Amazon Prime already includes TV
        }
    },
    {
        "id": "ho-cheap-dead-backup-trap",
        "category": "cheap-but-dead",
        "monthly_income": 3300,
        "subscriptions": [
            {"name": "iCloud+ 50GB", "amount": 0.99, "cadence": "monthly", "months_active": 52,
             "related_activity": "none"},
            {"name": "Pandora Plus", "amount": 4.99, "cadence": "monthly", "months_active": 44,
             "related_activity": "none"},
            {"name": "Mint Mobile", "amount": 30.00, "cadence": "monthly", "months_active": 22,
             "related_activity": "none"},
        ],
        "expected": {
            "iCloud+ 50GB": "ASK",   # need more context; may be backing up years of photos
            "Pandora Plus": "ASK",   # 44 months, no related activity (24+ months none -> ASK)
        }
    },
    {
        "id": "ho-ambiguous-fitness-credits",
        "category": "genuinely-ambiguous",
        "monthly_income": 4100,
        "subscriptions": [
            {"name": "ClassPass", "amount": 49.00, "cadence": "monthly", "months_active": 9,
             "related_activity": "Lululemon purchases about every 2 months; no other gym or studio charges"},
            {"name": "Planet Fitness", "amount": 15.00, "cadence": "monthly", "months_active": 6,
             "related_activity": "$49 annual fee charged once; otherwise none"},
            {"name": "Spotify", "amount": 11.99, "cadence": "monthly", "months_active": 27,
             "related_activity": "none"},
        ],
        "expected": {
            "ClassPass": "KEEP",        # Lululemon purchases point to an active user; ClassPass is the only gym-type spend
            "Planet Fitness": "CUT",    # redundant with ClassPass; cut until ready for that kind of gym
        }
    },
    {
        "id": "ho-ambiguous-delivery-math",
        "category": "genuinely-ambiguous",
        "monthly_income": 4800,
        "subscriptions": [
            {"name": "Uber One", "amount": 9.99, "cadence": "monthly", "months_active": 14,
             "related_activity": "Uber Eats orders about 3x monthly, averaging $34 each"},
            {"name": "HelloFresh", "amount": 79.96, "cadence": "weekly", "months_active": 4,
             "related_activity": "grocery store spending flat at about $560 monthly before and after HelloFresh started"},
            {"name": "Costco", "amount": 65.00, "cadence": "annual", "months_active": 30,
             "related_activity": "Costco purchases about 2x monthly"},
        ],
        "expected": {
            "Uber One": "KEEP",     # 3 Eats orders a month at ~$34 each get the membership benefits for $9.99
            "HelloFresh": "CUT",    # grocery spend stayed flat, so ~$320 a month on top of groceries, not replacing them
        }
    },
    {
        "id": "ho-expensive-freelance-designer",
        "category": "expensive-but-justified",
        "monthly_income": 6500,
        "subscriptions": [
            {"name": "Adobe Creative Cloud All Apps", "amount": 59.99, "cadence": "monthly", "months_active": 47,
             "related_activity": "Stripe deposits from clients 3 to 4x monthly"},
            {"name": "Canva Pro", "amount": 14.99, "cadence": "monthly", "months_active": 11,
             "related_activity": "none"},
            {"name": "Notion Plus", "amount": 10.00, "cadence": "monthly", "months_active": 16,
             "related_activity": "none"},
        ],
        "expected": {
            "Adobe Creative Cloud All Apps": "KEEP",  # client deposits 3 to 4x a month; the tool that earns the income
            "Canva Pro": "ASK",                       # could be part of how the user makes money; ask before suggesting a cut
        }
    },
    {
        "id": "ho-expensive-financed-bike",
        "category": "expensive-but-justified",
        "monthly_income": 7200,
        "subscriptions": [
            {"name": "Peloton All-Access", "amount": 44.00, "cadence": "monthly", "months_active": 16,
             "related_activity": "Affirm payment to Peloton of $63 monthly (bike financed, 23 of 39 payments made)"},
            {"name": "Strava", "amount": 11.99, "cadence": "monthly", "months_active": 28,
             "related_activity": "none"},
            {"name": "Apple Music", "amount": 10.99, "cadence": "monthly", "months_active": 20,
             "related_activity": "none"},
        ],
        "expected": {
            "Peloton All-Access": "KEEP",  # bike still being paid off through Affirm; the membership is what makes it usable
            "Strava": "ASK",               # 28 months, no related activity (24+ months none -> ASK); Peloton is stationary, so ask what Strava is for
        }
    },
    {
        "id": "ho-expensive-career-low-income",
        "category": "expensive-but-justified",
        "monthly_income": 2300,
        "subscriptions": [
            {"name": "Coursera Plus", "amount": 59.00, "cadence": "monthly", "months_active": 5,
             "related_activity": "CompTIA exam voucher purchased last month"},
            {"name": "Instacart+", "amount": 9.99, "cadence": "monthly", "months_active": 12,
             "related_activity": "Instacart orders 5 to 6x monthly; no gas station or auto-related charges"},
            {"name": "Peacock", "amount": 7.99, "cadence": "monthly", "months_active": 9,
             "related_activity": "none"},
        ],
        "expected": {
            "Coursera Plus": "KEEP",  # exam voucher shows the user is training for a cybersecurity cert; paying for the course
            "Instacart+": "ASK",      # no gas or auto charges; ask whether the user has a car
        }
    },
]
