# Fraud engine (Python 3)
Purpose: flag suspicious accounts in synthetic bank transactions. See README.
- Layout: package in src/fraud_engine/, tests in tests/.
- Setup: pip install -e . then pip install pytest
- Test: python -m pytest
- Run: python src/main.py (from the repo's main folder; writes transactions.csv and report.csv there)
- Data: synthetic only. Never real bank or LEADS data, not even in tests.
- Send: python src/main.py --send posts every alert to the Make webhook and costs credits. A plain run never sends.
- Secret: MAKE_WEBHOOK_URL lives only in .env (git-ignored). Never commit, print, log or paste it. On request errors print only the exception type, never its message.
- send() returns the reply text on success, None on failure, "unknown" on a timeout. Only connection errors are retried (3 attempts, 10 s wait). A timeout is never retried.
- Style: type hints, small functions, a docstring on each public function.
- Workflow: tests first. Run the tests before saying you're finished.
- Don't add libraries without asking me.