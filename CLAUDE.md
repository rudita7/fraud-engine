# Fraud engine (Python 3)
Purpose: flag suspicious accounts in synthetic bank transactions. See README.
- Layout: package in src/fraud_engine/, tests in tests/.
- Setup: pip install -e . then pip install pytest
- Test: python -m pytest
- Run: python src/main.py (from the repo's main folder; writes transactions.csv and report.csv there)
- Data: synthetic only. Never real bank or LEADS data, not even in tests.
- Style: type hints, small functions, a docstring on each public function.
- Workflow: tests first. Run the tests before saying you're finished.
- Don't add libraries without asking me.