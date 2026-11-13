# Each scenario: subscriptions the model sees, plus expected answers
# for ONLY the subscriptions being tested. Unmarked ones are ignored in scoring.

TEST_CASES = [
    {
        "id": "redundancy-mid-income",
        "category": "obvious-redundancy",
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
    "id": "cheap-but-dead-low-income-gaming",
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
    "category": "expensive-but-justified",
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
{
    "id": "expensive-but-justified-high-income",
    "category": "expensive-but-justified",
    "monthly_income": 9500,
    "subscriptions": [
        {"name": "Equinox", "amount": 215.00, "cadence": "monthly", "months_active": 22,
         "related_activity": "athletic apparel and supplement purchases 2-3x monthly; recurring parking charges near the gym location on weekday mornings"},
        {"name": "Spotify", "amount": 11.99, "cadence": "monthly", "months_active": 38,
         "related_activity": "none"},
        {"name": "Netflix", "amount": 15.49, "cadence": "monthly", "months_active": 29,
         "related_activity": "none"},
    ],
    "expected": {
        "Equinox": "KEEP",   # at 2.3% of the monthly income, it doesn't effect you one bit.
    }
},
 # --- REDUNDANCY (2nd case) ---------------------------------------------
    {
        "id": "redundancy-high-income",
        "category": "obvious-redundancy",
        "monthly_income": 9500,
        "subscriptions": [
            {"name": "Dropbox Plus", "amount": 11.99, "cadence": "monthly", "months_active": 44,
             "related_activity": "none"},
            {"name": "Google One 2TB", "amount": 9.99, "cadence": "monthly", "months_active": 19,
             "related_activity": "none"},
            {"name": "iCloud 2TB", "amount": 9.99, "cadence": "monthly", "months_active": 51,
             "related_activity": "recurring Apple ecosystem purchases; App Store charges monthly"},
            {"name": "Spotify", "amount": 11.99, "cadence": "monthly", "months_active": 33,
             "related_activity": "none"},
        ],
        "expected": {
            "Dropbox Plus": "CUT",      #
            "Google One 2TB": "CUT",    # One of the cheappest on here and very versitile, but why another storge outside the Apple ecosystem?
            "iCloud 2TB": "KEEP",        # Still pretty cheap, and the longest of the three, meaning there is a usecase for it
        }
    },
 
    # --- EXPENSIVE BUT JUSTIFIED (3rd case, mid income) --------------------
    {
        "id": "expensive-but-justified-mid-income",
        "category": "expensive-but-justified",
        "monthly_income": 4200,
        "subscriptions": [
            {"name": "WeWork All Access", "amount": 299.00, "cadence": "monthly", "months_active": 14,
             "related_activity": "coffee and lunch purchases within two blocks of the location, 4x weekly on weekdays; no other office-related spend"},
            {"name": "Adobe Creative Cloud", "amount": 59.99, "cadence": "monthly", "months_active": 27,
             "related_activity": "recurring client deposits averaging $2,100/month labeled as invoice payments"},
            {"name": "NYT", "amount": 4.00, "cadence": "monthly", "months_active": 40,
             "related_activity": "none"},
        ],
        "expected": {
            "WeWork All Access": "ASK",   # Work was alredy in motion, with income coming in prior to WeWork. This is a expense creep, unless there is a reason you need the space
            "Adobe Creative Cloud": "KEEP",# Income is coming in because of this tool
        }
    },
 
    # --- SEASONAL (2nd case) -----------------------------------------------
    {
        "id": "seasonal-high-income",
        "category": "seasonal",
        "monthly_income": 9500,
        "subscriptions": [
            {"name": "TurboTax Live", "amount": 21.99, "cadence": "monthly", "months_active": 16,
             "related_activity": "no tax-related activity since April; IRS payment processed in April of each of the last two years"},
            {"name": "MLB.TV", "amount": 29.99, "cadence": "monthly", "months_active": 26,
             "related_activity": "no baseball-related purchases Nov-Mar; ticket and merchandise purchases cluster Apr-Oct"},
            {"name": "Netflix", "amount": 15.49, "cadence": "monthly", "months_active": 61,
             "related_activity": "none"},
        ],
        "expected": {
            "TurboTax Live": "CUT",  # Too much down time, and isonly used one month out of the year
            "MLB.TV": "KEEP",         # Only four months of no MLB, it's a low cost to still take on
        }
    },
 
    # --- CHEAP-BUT-DEAD (case 1, low income) -------------------------------
    {
        "id": "cheap-but-dead-low-income",
        "category": "cheap-but-dead",
        "monthly_income": 2800,
        "subscriptions": [
            {"name": "Audible Plus", "amount": 7.95, "cadence": "monthly", "months_active": 23,
             "related_activity": "no Audible credit purchases or Amazon book orders in 16 months"},
            {"name": "Babbel", "amount": 8.95, "cadence": "monthly", "months_active": 19,
             "related_activity": "no language-related purchases; no international travel or currency exchange activity since signup"},
            {"name": "Spotify", "amount": 11.99, "cadence": "monthly", "months_active": 35,
             "related_activity": "none"},
        ],
        "expected": {
            "Audible Plus": "CUT",  # Not being in use for over a year, and yet is still paying for said service
            "Babbel": "CUT",        #
                                    # Spotify unscored on purpose: Part of the Basecase
        }
    },
 
    # --- CHEAP-BUT-DEAD (case 2, mid income) -------------------------------
    {
        "id": "cheap-but-dead-mid-income",
        "category": "cheap-but-dead",
        "monthly_income": 4200,
        "subscriptions": [
            {"name": "MyFitnessPal Premium", "amount": 19.99, "cadence": "monthly", "months_active": 31,
             "related_activity": "no gym membership, athletic gear, or supplement purchases in 24 months; grocery spend unchanged since signup"},
            {"name": "Nintendo Switch Online", "amount": 3.99, "cadence": "monthly", "months_active": 42,
             "related_activity": "no Nintendo eShop purchases in 20 months"},
            {"name": "iCloud 50GB", "amount": 0.99, "cadence": "monthly", "months_active": 55,
             "related_activity": "recurring App Store charges monthly"},
        ],
        "expected": {
            "MyFitnessPal Premium": "CUT",     #
            "Nintendo Switch Online": "KEEP",   # User is defentely using online mode. No transaction signal either way 
        }
    },
 
    # --- GENUINELY AMBIGUOUS (low income) ----------------------------------
    {
        "id": "ambiguous-low-income",
        "category": "genuinely-ambiguous",
        "monthly_income": 2800,
        "subscriptions": [
            {"name": "Coursera Plus", "amount": 59.00, "cadence": "monthly", "months_active": 7,
             "related_activity": "no education-related spend, no tuition payments, no employer reimbursement deposits; no change in income during the period"},
            {"name": "Hulu", "amount": 9.99, "cadence": "monthly", "months_active": 28,
             "related_activity": "none"},
            {"name": "NYT", "amount": 4.00, "cadence": "monthly", "months_active": 44,
             "related_activity": "none"},
        ],
        "expected": {
            "Coursera Plus": "ASK",  # Is the User currently in a course right now?
        }
    },
 
    # --- GENUINELY AMBIGUOUS (high income) ---------------------------------
    {
        "id": "ambiguous-high-income",
        "category": "genuinely-ambiguous",
        "monthly_income": 9500,
        "subscriptions": [
            {"name": "Masterclass", "amount": 20.00, "cadence": "monthly", "months_active": 13,
             "related_activity": "no related purchases; no pattern either direction"},
            {"name": "Notion Plus", "amount": 12.00, "cadence": "monthly", "months_active": 9,
             "related_activity": "no other productivity software subscriptions; no business income deposits"},
            {"name": "Peloton All-Access", "amount": 44.00, "cadence": "monthly", "months_active": 18,
             "related_activity": "athletic apparel purchases 1x in 18 months; no other fitness spend; no gym membership"},
            {"name": "Spotify", "amount": 11.99, "cadence": "monthly", "months_active": 30,
             "related_activity": "none"},
        ],
        "expected": {
            "Masterclass": "ASK",           # Is the user looking at Masterclass for a diffrent usecase?
            "Peloton All-Access": "CUT",    # User started strong but gave up, based on the spend of fitness related stuff
        }
    },
 
    # --- MIXED SIGNAL (bonus case — the HelloFresh inverse) ----------------
    {
        "id": "mixed-signal-mid-income",
        "category": "expensive-but-justified",
        "monthly_income": 4200,
        "subscriptions": [
            {"name": "HelloFresh", "amount": 79.96, "cadence": "monthly", "months_active": 11,
             "related_activity": "grocery spend DOWN 35% since signup; no restaurant or delivery increase"},
            {"name": "DoorDash DashPass", "amount": 9.99, "cadence": "monthly", "months_active": 16,
             "related_activity": "DoorDash orders 6-8x monthly averaging $34 each"},
            {"name": "Netflix", "amount": 15.49, "cadence": "monthly", "months_active": 38,
             "related_activity": "none"},
        ],
        "expected": {
            "HelloFresh": "KEEP",          # Grocery spend is down becuase of this subscription. Highly valuble
            "DoorDash DashPass": "ASK",   # The extra money for food that your spending on DoorDash, Can the HelloFresh subscription be a better option to cover this as well?
        }
    },


]