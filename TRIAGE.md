# Alert triage test: 20 synthetic alerts

Status: two runs done on Dec 28, 2026. Run 1 (about 11:53 Dhaka time) is the baseline; run 2 (about 12:25) is after the prompt and labels were changed (see "Second run" below). The text up to "Not measured yet" describes run 1. It was run as it is, on purpose, with the known mismatch between my labels and the AI prompt left in. The numbers below were read from `results_20_alerts.csv` and from Make's run history.

All data is synthetic. No real bank, LEADS or IDCOL data is used anywhere in this project.

## What this tests

The fraud engine flags accounts and builds one alert per flag. With `--send`, each alert is posted to a Make scenario ("Fraud alert triage v1"). The scenario:

1. receives the alert on a webhook,
2. drops any alert that is missing one of the six required fields (alert_id, account_id, amount, rule_fired, timestamp, engine_score),
3. asks an AI step for a risk word (low, medium or high) and a one-line reason,
4. replies to the engine, then routes the alert to Slack (high) or Airtable (medium, low).

This test sends 20 known alerts and compares the risk the scenario returns with a risk I decided in advance.

## The test set and the labels

- `tests/data/alerts_20.json`: 20 alerts, A001 to A020, all with rule_fired "velocity". A019 has no amount and A020 has no account_id, so the scenario filter should drop them.
- `tests/data/alerts_20_labels.csv`: the expected risk for each alert (columns alert_id and my_label).

Important: the labels were NOT written by me. Claude wrote them, using this rule:

| Label | Rule |
| --- | --- |
| high | engine score at least 0.7 and amount at least 40,000 |
| low | engine score at most 0.35 and amount under 10,000 |
| medium | everything else |
| filtered | A019 and A020 (a required field is missing) |

The rule was fixed before the run and was not checked against the AI prompt. That turned out to matter (see Results).

Agreement is reported over A001 to A018. A019 and A020 get their own line.

## How to run

```
python src/send_test_set.py            # dry run: prints the number of alerts, sends nothing
python src/send_test_set.py --send     # real run: posts all 20 alerts to the Make webhook
```

The webhook address is read from `MAKE_WEBHOOK_URL` in a git-ignored `.env` file. It is never printed or committed. A real run posts real rows to Slack and Airtable and uses Make credits.

Each reply is turned into one word by `risk_from_reply`:

| Reply from `send` | Word written |
| --- | --- |
| None (connection failed after 3 tries, or an error status) | failed |
| "unknown" (10 second timeout, never retried) | timeout |
| "Accepted" (Make's default reply) | accepted |
| JSON with a risk key | the risk value |
| JSON without a risk key | No risk field |
| anything else | random text |

Results are written one row at a time to `results_20_alerts.csv` (columns alert_id, label, expected_label, matched, raw_reply), so a crash at alert 15 still leaves rows 1 to 14.

## Results (run of Dec 28)

| Item | Value |
| --- | --- |
| Alerts sent | 20 |
| Agreement over A001 to A018 | 7 of 18 matched (A001, A002, A006, A008, A009, A013, A018) |
| A019 and A020 (expected "filtered") | both came back "Accepted", so both are recorded as a mismatch ("accepted" is not "filtered") |
| Timeouts | 0 |
| Failed (no reply) | 0 |
| Alerts lost (sent but not triaged) | 0 of the 18 complete alerts: all 18 got a JSON reply |
| Make runs | 20 runs, all "success" |
| Make credits | about 77 in total (76.96): about 4.16 per triaged alert, 1 per dropped alert |
| Time | the 20 alerts took about 35 seconds in total; each triaged alert took about 1 to 3 seconds in Make |

What came back for A001 to A018, against what I expected:

| Expected \ Returned | high | medium | low |
| --- | --- | --- | --- |
| high (5) | 5 | 0 | 0 |
| medium (6) | 6 | 0 | 0 |
| low (7) | 4 | 1 | 2 |

So the scenario returned "high" for 15 of the 18 alerts. Row by row: see `results_20_alerts.csv`.

### Why the agreement is low

The mismatch I predicted is real, and the AI is not the one at fault. Reading its one-line reasons, it follows the prompt correctly. The prompt adds 0.1 to the score for every full $100 above $500, then clamps to 1. An amount of about $1,100 already adds 0.6, so almost any amount above that is "high" whatever the engine score is. For example, A017 (amount 5,000, engine score 0.3333) gets 4.5 added and clamps to 1. I had labelled it "low".

Only amounts up to about $800 can come back low or medium, and in this test set only A002, A008 and A015 have such amounts. So the amount rule in the prompt dominates the engine score. My labels were built on the engine score and on much larger amounts, so the two rules disagree for 11 of the 18 alerts.

This is a finding about the test and about the prompt, not a bug in the engine code.

## Second run (Dec 28, about 12:25 Dhaka time)

What changed between the runs, both on Rudi's decision on Dec 28:

1. The amount rule in the AI prompt (Make scenario "Fraud alert triage v1", the AI step, step 2). Before: for every full $100 above $500, add 0.1 to the score. After: for every full $100 above $10,000, add 0.001. Nothing else in the prompt changed. The reason: the old rule pushed almost any amount over about $1,100 to "high" whatever the engine score was. The test set's amounts run from $300 to $250,000 with a median of $9,500, so $10,000 splits it cleanly. The 0.001 step keeps the engine score in play (for example $48,000 adds 0.38).
2. The expected labels (`tests/data/alerts_20_labels.csv`) were recalculated with the new rule: clamp the engine score, add the amount bump, clamp again, then low up to 0.4, medium above 0.4 up to 0.6, high above 0.6. A019 and A020 stay "filtered". The original labels are kept as `tests/data/alerts_20_labels_v1.csv`. Five labels changed from medium to high: A004, A005, A010, A012, A016. New label counts over A001 to A018: 10 high, 7 low, 1 medium.

Results of run 2 (read from `results_20_alerts.csv` and Make's run history):

| | Run 1 (baseline) | Run 2 |
|---|---|---|
| Matched, A001 to A018 | 7 of 18 | 18 of 18 |
| Returned (high / medium / low) | 15 / 1 / 2 | 10 / 1 / 7 |
| A019 and A020 | "Accepted" (mismatch with "filtered") | same |
| Timeouts and failures | none | none |
| Make runs | 20, all success | 20, all success |
| Credits | about 77 | about 77 |

Two cautions about the 18 of 18:

- The labels now come from the same formula as the prompt. So this run shows that the AI follows the prompt's arithmetic (clamping, the amount bump and the cut-offs). It does not show that the rule is a good one. In run 1 the labels came from a different rule, and that is why the match was low.
- Only one alert (A007) is labelled medium, so medium is barely tested. A better test set would add alerts with mid-range scores and amounts under $10,000.

The A019 and A020 mismatch is how the comparison is set up, not a fault: Make drops those alerts and answers "Accepted", while the label says "filtered".

Where the alerts landed (checked after run 2, see "Slack and Airtable check" below).

## Slack and Airtable check (Dec 28, about 12:30 Dhaka time)

Slack, read directly from the channel #fraud-engine-high-alert:

- Run 1: 15 high-risk messages, one per alert the AI returned "high" for (A001, A003, A004, A005, A006, A007, A009, A010, A011, A012, A013, A014, A016, A017, A018).
- Run 2: 10 high-risk messages (A001, A004, A005, A006, A009, A010, A012, A013, A016, A018), the same 10 alerts that the new labels say are high.
- No message was posted for A019 or A020, so the filter dropped them as intended. No "unlabelled" message was posted for any alert.

Airtable, read from Make's record of what Airtable replied (I did not open the Airtable tables):

- Run 2, A017 (low): a record was created in the "Fraud engine alert table" (Airtable replied with a record id).
- Run 2, A007 (medium): a record was created in the "Fraud engine review queue" (Airtable replied with a record id).
- The other medium and low alerts, and all of run 1, were not checked one by one. Each of those Make runs shows as successful.

## Scale: what has been measured

The engine and the triage step were tested at different sizes. Keep them apart.

| Part | Size tested | Result |
|---|---|---|
| Engine (loading, velocity rule, scoring, ranking, report rows) | 100,000 synthetic transactions, 1,000 accounts, seed 42 | median 1.8 seconds over 10 runs (fastest 1.4, slowest 5.0, the slowest being the first run after the file was created) |
| Triage in Make (webhook, AI step, Slack or Airtable) | 20 synthetic alerts, run twice | about 35 seconds per run, about 77 credits, no timeouts or failures, 20 of 20 runs successful |

The 1.8 second figure is the engine only, on an Intel Core i5-8250U laptop with 4 GB of RAM (details in the main README). It does not include the triage. The triage has not been run on anything near 100,000 transactions. Each triaged alert costs about 4.16 Make credits, so a large batch has a real cost and may meet Make's rate limits. That is untested and is listed under "Not measured yet".

## What broke and how we fixed it

Building the test script, in order:

1. I read the JSON file with `csv.DictReader`. It did not crash, but it treated the first line `[` as the header and returned wrong data. Fix: `json.load` for a JSON file.
2. A loop appended to the list it was looping over, so it never ended. Fix: build a new list.
3. `risk_from_reply` first took the alert and called `send`, which would have posted for real during a test. Fix: it takes the reply as input and never calls `send`, so it can be tested with fake replies.
4. The lookup dictionary used the literal word as its key, so every label overwrote the last. Fix: the key is the alert_id value.
5. An unexpected reply ("hello") made `risk_from_reply` return None. Fix: a final `else` marker, so every path returns a value.
6. The results CSV had blank lines between rows on Windows. Fix: open the file with `newline=""`.
7. The `--send` check used `sys.argv[1]`, which raises IndexError on a normal run, and rows were written after the loop. Fix: `"--send" in sys.argv`, and write each row inside the loop.
8. The commit that was meant to add the labels (`0fd5880`) contains an EMPTY `alerts_20_labels.csv` (0 bytes). The labels were in the working copy but not saved to disk when I committed, so git recorded an empty file. Found on Dec 28 when `git diff` showed all 21 label lines as new. Fix: check `git diff` and `git show --stat` before committing, and commit the filled file. Not fixed in git yet.

Found during the run:

9. The expected labels and the AI prompt used two different rules (described above). Not fixed yet, on purpose: this run is the baseline.
10. A dropped alert and a triaged alert are told apart only by the reply. A019 and A020 came back "Accepted" (plain text), the other 18 came back as JSON. `send_test_set.py` shows this, because it keeps the reply. But `main.py --send` counts every non-failed reply as a success, so it cannot tell a dropped alert from a triaged one. Not fixed yet.

Small leftovers noticed in `src/send_test_set.py` (not fixed yet): the two `print(compare(...))` test lines at the bottom still run on every execution, and the file is not committed yet.

## Answered by this run

- A filtered alert (A019, A020) gets the reply "Accepted" from Make, and uses 1 credit and no AI step.
- 10 seconds was enough: no timeouts in 20 alerts.

## Not measured yet

- Airtable was checked only partly (see "Slack and Airtable check"): two Airtable replies were read, and the Airtable tables themselves were not opened.
- The triage step at scale. It was run on 20 alerts only. A batch of hundreds or thousands of alerts, Make's rate limits, and real timeouts have not been tested.

## Next

Done on Dec 28: the prompt and the labels now use the same rule and the rerun matched 18 of 18 (see "Second run"), and the Slack posts were checked. Left: a larger test set with more medium alerts and labels set independently of the prompt, a look at the Airtable tables themselves, a triage run on a larger batch, and a `main.py --send` that can tell "Accepted" from a triage result.
