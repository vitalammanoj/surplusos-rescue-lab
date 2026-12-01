# Kiro hooks to configure in the Kiro UI

Create hooks using the trigger/action options available in your installed Kiro version. Do not paste an invented hook schema.

Recommended hooks:
1. On save for `backend/app/policy.py` or `backend/app/optimizer.py`, run `python -m pytest -q backend/tests` and surface failures.
2. On changes to API state-transition handlers, run ledger tests and a check that the handler appends an event.
3. Before commit, run formatter/lint if configured and the full test suite.

Record the actual trigger and action configuration in `docs/KIRO_USAGE.md` after testing it.
