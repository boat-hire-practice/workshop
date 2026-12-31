# Order late-fee
Continue the branch `stage/m1` of this repository. Deliver on a new branch `claude/late-fee--` and a number that isn't there yet.

You may change only: src/late.py, tests/test_late.py

Create `src/late.py` with a function `late(boat, hours)`. Every late hour costs the full hourly price of the boat, from `HOUR` in `src/hire.py`. The program reads a question as JSON, for example {"boat": "rowing", "hours": 2}, and prints the amount in cents as JSON. Write tests for it in `tests/test_late.py`.
