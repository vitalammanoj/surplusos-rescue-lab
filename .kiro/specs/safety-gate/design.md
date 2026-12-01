# Safety gate – design

Implement a pure Python function `evaluate_lot(lot, now)` returning a `PolicyEvaluation` with `ELIGIBLE`, `NEEDS_INFORMATION`, or `BLOCKED` status. Every rule result has a stable rule ID, outcome, message, legal reference and evidence field. Missing information is not a pass. The ruleset is versioned. Do not hard-code universal time/temperature thresholds from general guidance; a category-specific handling profile must be explicitly selected and reviewed. The result is decision support only.
