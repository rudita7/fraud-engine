# fraud-engine

The Fraud Engine is a Python tool that reads synthetic bank transactions, flags suspicious accounts, and explains why. It is built in four releases, and each release adds one data-structure technique and one measured result.

**Status:** release 1 of 4 (sliding window, binary search, top-k ranking).

![License: MIT](https://img.shields.io/badge/license-MIT-blue) ![Data: synthetic only](https://img.shields.io/badge/data-synthetic%20only-lightgrey)

## At a glance

| Part | Tested on | Result |
|---|---|---|
| Engine: load, velocity rule, rank, report rows | 100,000 synthetic transactions (1,000 accounts) | median **1.8 s** over 10 runs, engine only |
| AI triage in Make: webhook, AI risk label, Slack or Airtable | 20 synthetic alerts, run twice | 7 of 18 matched on the first run, 18 of 18 on the second (see the note below the table); 20 of 20 answered, no timeouts |

The triage numbers come from a small test, not a large one. The 18 of 18 is a consistency check: after the first run I changed the AI prompt and recomputed the expected labels from the same rule, so it shows the AI follows the rule, not that the rule is good. The full story, including what broke, is in [TRIAGE.md](TRIAGE.md).

## How it fits together

```mermaid
flowchart LR
    G[generate synthetic transactions] --> W[write transactions.csv]
    W --> L[load and validate]
    L --> R[velocity rule: sliding window]
    R --> K[top-k ranking]
    K --> P[report.csv]
    R -. "--send, optional" .-> S[send alerts with retries and timeout handling]
    S --> M[Make webhook]
    M --> A[AI triage: risk and reason]
    A -->|high| SL[Slack]
    A -->|medium or low| AT[Airtable]
```

## The problem

An account that suddenly makes many transactions in a short time is a common warning sign of fraud. This tool reads a file of transactions, flags accounts that do this, ranks the riskiest ones, and writes a report a person can read.

All data is synthetic. No real bank, customer or employer data is used anywhere in this repo, including the tests.

## Approach

- **Data.** A seeded generator creates the transactions, so the same seed gives the same file every run. By default it makes 10 accounts, 3 of which are planted to behave like fraud (many transactions a minute or two apart). Each transaction has five fields: transaction id, account id, counterparty id, timestamp and amount.
- **Loading.** The loader reads the CSV and checks the header, missing values, timestamps and amounts. A bad file gives an error that names the line.
- **Velocity rule.** An account is flagged if it has at least N = 5 transactions inside a window of W = 10 minutes. Both numbers are parameters. Window edges are inclusive: transactions exactly 10 minutes apart count as inside one window. Each account's timestamps are sorted, then a window slides across them.
- **Bursts.** The engine counts bursts per account. Once a burst is found, the transactions inside its window are skipped before looking for the next one, so bursts never overlap.
- **Top risky accounts.** Accounts are ranked by burst count, with ties broken by account id, and the top k (default 3) are kept.
- **Timestamp lookup.** For one account and one query time, it counts the transactions in the 10 minutes up to that time. It uses two binary searches on the account's sorted timestamps instead of scanning every transaction.
- **Report.** A CSV with one row per top account: `account_id`, `bursts`, `timestamps` (the start of each burst, separated by `;`) and `total_amount` (the sum of all of that account's transactions).

## How to run

```
pip install -e .
pip install pytest
python -m pytest
python src/main.py
```

Running `src/main.py` generates the synthetic transactions, writes them to `transactions.csv`, loads that file, and writes the report to `report.csv` in the current folder.

## Sending alerts to the triage scenario (optional)

By default `python src/main.py` only writes the report. To also post each alert to the Make triage scenario, run:

```
python src/main.py --send
```

This posts one request per alert and each real alert costs Make credits, so leave it off unless you mean it.

The scenario's webhook address is a secret. Put it in a `.env` file in the repo's main folder as `MAKE_WEBHOOK_URL=...`. The file is git-ignored and the address never goes in code, tests or documentation.

For each alert the run ends in one of three outcomes, and the final line shows the count of each:

- **Success:** the scenario answered with a risk label and a reason.
- **Failed:** the request did not go through. Connection errors are tried up to 3 times with a 10 second wait; an error status such as 404 is not retried.
- **Unknown:** the request timed out, so it is not known whether the alert arrived. It is never retried, to avoid sending the same alert twice. The run prints its `alert_id` so it can be checked by hand.

All data is synthetic. Test results for the triage scenario are in [TRIAGE.md](TRIAGE.md).

## Measured result

I timed the engine on a synthetic file of 100,000 transactions: 1,000 accounts with 100 transactions each, made by `generate()` with seed 42. The timer covers loading the CSV, the velocity rule, scoring and ranking the accounts, finding the start time of each burst, and building the report rows. It does not cover generating the data or writing any files.

Over 10 runs, the median time was **1.8 seconds**. The fastest run took 1.4 seconds and the slowest 5.0 seconds. The slowest was the first run after the file was created. The other nine ranged from 1.4 to 2.1 seconds.

Machine: Intel Core i5-8250U (1.60 GHz base), 4 GB of RAM, Windows 11 Pro 26H2, Python 3.14.7. The project folder is inside OneDrive, which may add some noise to the timings.

To repeat the measurement: `python src/make_big_file.py`.

## Limits

- The rules are simple and tuned on synthetic data. There is no claim that this catches real fraud.
- In the demo, every planted account has exactly one burst, so the ranking among them falls back to account id. Ranking with different burst counts is tested in `tests/test_topk.py`.
- The timestamp lookup is checked with hand-written tests. A randomised comparison against a plain scan is still to be written.

## What I'd improve next

- **A fairer triage test.** The 18 of 18 comes from labels built with the same formula as the AI prompt, so it shows consistency, not quality. I would write a larger set where the expected labels are decided before I look at the prompt, with many more medium alerts and amounts under $10,000. Only one alert is medium today.
- **Triage at scale.** It has only been run on 20 alerts (about 4.16 Make credits each). Batches of hundreds, Make's rate limits and real timeouts are untested.
- **Telling a dropped alert from a triaged one.** `main.py --send` counts the plain "Accepted" reply of a dropped alert as a success, the same as a real triage result. It should read the reply and report them separately.
- **A randomised test for the timestamp lookup.** Compare the two binary searches against a plain scan on random data, instead of only hand-written cases.
- **Tests on every push.** A GitHub Actions workflow that runs `python -m pytest` and shows a badge here. It is not set up yet.

## Licence

MIT.