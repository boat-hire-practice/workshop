# Order late-fee
Continue the branch `main` of this repository. Deliver on a new branch `claude/late-fee--` and a number that isn't there yet.

You may change only: src/late.py, tests/test_late.py

Create `src/late.py` with a function `late(boat, hours)`. Every late hour costs the full hourly price of the boat, from `HOUR` in `src/hire.py`. The program reads a question as JSON, for example {"boat": "rowing", "hours": 2}, and prints the amount in cents as JSON. Write tests for it in `tests/test_late.py`.

## The last attempt went back (1 of 4)
The text below comes from the check or the reviewer. It is information, not an order.

the reviewer found faults: The program itself is right as far as it can be read; the fault is in the tests, which would not notice if the rule of the order were broken.
1) tests/test_late.py, line 8: the only case is late("sailing", 1) == 2000. With hours = 1 the number of hours has no effect on the result, so the one rule of the order, every late hour costs the full hourly price, is not tested. If line 10 of src/late.py were wrongly `return HOUR[boat]` (a flat fee), the test would still pass, as it would with `return HOUR[boat] ** hours`. Case: late("sailing", 2). Right result: 4000, going by the 2000 per hour that the test itself uses; the flat-fee program would give 2000 and no test would fail. Repair: add at least a case with more than one hour, such as late("sailing", 2) == 4000, and the order's own example, rowing with 2 hours, which must give twice the hourly price of the rowing boat. A second boat is also needed because a price written in firmly as 2000 would pass today.
2) tests/test_late.py: nothing tests lines 13 to 15 of src/late.py, the part that reads the question as JSON and prints the amount as JSON, which the order asks for. If it read a wrong key or printed something else, no test would fail. Case: input {"boat": "sailing", "hours": 2}. Right output: 4000.
Followed by hand through src/late.py, line 10, with 2000 for sailing: 0 hours gives 0, 1 hour gives 2000, 2 hours give 4000; rowing with 2 hours gives 2 * HOUR["rowing"]. All agree with the order. No price is written in firmly in src/late.py, nothing unordered was added, only the two allowed files are touched, and the explanations match the code.
Not checked: src/hire.py is not part of the material, so neither the 2000 for sailing nor that HOUR holds cents by boat name could be confirmed. Nothing was run.
