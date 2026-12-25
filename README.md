# Subscout Analyze: evaluation

This repo scores an AI feature that reads someone's recurring subscriptions and answers KEEP, CUT or ASK for each one. ASK means the bank data can't settle it, so the app should ask the user.

I decided the right answers before running anything, then measured how often the model agreed with me.

The feature runs in [subscout-analyze-android](https://github.com/OEThe11/subscout-analyze-android) and calls Claude through [subscout-proxy](https://github.com/OEThe11/subscout-proxy).

## Results

Claude Haiku 5.5 (`claude-haiku-5-5`), `max_tokens` 2000, one run per set, December 24, 2026.

| My label | Tuned set | Held-out set | Both |
|---|---|---|---|
| KEEP | 10 of 10 | 7 of 8 | 17 of 18 |
| CUT | 5 of 12 | 4 of 6 | 9 of 18 |
| ASK | 2 of 4 | 0 of 8 | 2 of 12 |
| **All** | **17 of 26 (65.4%)** | **11 of 22 (50.0%)** | **28 of 48 (58.3%)** |
| Replies parsed | 14 of 14 | 11 of 11 | 25 of 25 |

Answering KEEP to everything would score 18 of 48 (37.5%).

- **Tuned set:** 14 scenarios, 26 scored decisions. I iterated on the prompt against these.
- **Held-out set:** 11 scenarios, 22 scored decisions. The prompt was never tuned on these.

## What I found

**My prompt and my labels disagreed about ASK.** The model matched my ASK label on 0 of 8 held-out decisions. When I read the misses, part of the cause was mine:

- The prompt says to KEEP on "long tenure at a low cost" and tells the model not to use ASK on cheap subscriptions.
- My held-out labels say ASK for anything over 24 months old with no related activity and no overlap.

For Medium at $5 a month, Pandora at $4.99 and iCloud+ at $0.99, those rules point in opposite directions. The model followed the prompt and I scored it wrong. Any model that follows this prompt would miss them.

**It rarely says CUT, and it is usually right when it does.** It answered CUT 10 times across both sets and agreed with me on 9. It caught 9 of the 18 subscriptions I would cut.

**Every reply parsed.** Haiku 5.5 rejects a pre-filled reply with a 400 error, so I dropped the pre-fill that used to force JSON. All 25 replies still parsed.

## How it works

1. `evaluate.py` sends each scenario to the model with the same prompt, model and token limit the app uses.
2. The raw reply is saved to `raw_replies.jsonl` before anything reads it, so a parser bug never costs a second API call.
3. A reply that stops for any reason except `end_turn` counts as a failure, because a user would see a cut-off answer.
4. The parser takes the text from the first `{` to the last `}`. If that fails it returns `None`, which keeps "no answer" separate from "nothing to recommend".
5. Failed replies stay out of accuracy and show up in the parse rate, so the two numbers always travel together.

The only evidence in any scenario is what a bank statement shows: price, billing cadence, months active and related charges. The app can't see usage, so the test cases can't either.

## Limits

- **One run per set.** Model output varies between runs, and one decision is worth 4.5 points on the held-out set.
- **The sets are different mixes.** Held-out has 8 ASK labels against 4 in the tuned set. That makes the drop from 65.4% to 50.0% a poor measure of overfitting on its own.
- **I changed two held-out labels before the run.** Google One and Dropbox went from ASK to CUT because a third storage plan in the same scenario covered both. I had seen the tuned results by then, and no held-out output. Both changed labels passed. Under the old labels the held-out score would be 9 of 22 (40.9%). The change is commit `1370aa9`.
- **The sets share some services.** The held-out cloud storage scenario is close to one in the tuned set.
- **The labels are one person's judgment.** Someone with different views on spending would label some of these differently.
- **The older 73.1% doesn't compare.** I measured it on Claude Sonnet 4.5 with a pre-filled reply. The app ships a different model, so I measured again.

## Next

1. Decide what ASK means for a cheap, old, silent subscription, and make the prompt and the labels say the same thing.
2. Write a fresh held-out set. Once this one shapes a prompt change, it stops being held out.
3. Run each set several times and report the spread.

## Run it

```bash
python -m venv .venv
source .venv/Scripts/activate   # Windows Git Bash. Use .venv/bin/activate on Mac or Linux
pip install -r requirements.txt
export ANTHROPIC_API_KEY="your-key"

python -m pytest               # parser tests, no API calls
python evaluate.py             # tuned set, 14 calls
python evaluate.py held-out    # held-out set, 11 calls
```

Full output from the runs above is in `tuned_run.txt` and `held_out_run.txt`.

## AI assistance

Claude drafted the held-out scenarios. I set every label and reason, because the feature runs on Claude and a model shouldn't write its own answer key. I also used Claude as a coach and reviewer while building the harness.
