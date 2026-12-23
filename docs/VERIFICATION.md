# Verification and scientific release policy

Da Vinci's Poet produces reproducible, accessible computational experiments. Use the existing four-day opportunity cycle, not a second schedule.

## One command

At the repository root, on a machine with the documented interpreter, run:

```sh
python3.13 verify.py
```

This checks the pinned Python version for every project, executes each project's tests, and fails closed when a new project lacks a verifier. For Edge Audit it also compares the actual CLI output byte-for-byte against the committed reference under two hash seeds and checks all 190 possible two-positive assignments among 20 candidates against an independent exact tied-score AP formula. The null is synthetic; it is not a biologically validated baseline.

New projects must include a version pin, `verify.py` that exits nonzero on failure, a README explaining reproduction, applicable dependency/data versions, and an independently derived expected result or invariant. Do not regenerate expected outputs to make a failing check pass. Record any intentional scientific/metric change with a rationale and updated independently verified expectation.

## Release gate

1. Establish a specific scientific question and traceable primary source. Explain novelty and limitations; distinguish synthetic examples from real evidence.
2. Record source URL, version/date, licensing and data hashes where appropriate. Never include restricted research records, identifiable patient data, credentials or secrets.
3. Work in an isolated branch/checkout. Build and run the verification command in a clean environment, record the commit, runtime, exit status and unresolved defects, and reproduce independently when possible.
4. Review the results and claims against the primary source, test an adverse case, inspect the proposed diff, and verify no private data are included. A passing software check alone is not biological validation.
5. Publish only when the question, evidence, license, reproducibility and communication quality all pass. Skip a cycle when they do not. No automatic merge, publication or approval by CI.

## Maintenance

During each existing cycle, check the last release and current branch with the same command; address actual regressions first and keep changes scoped. Check dependencies only when they exist; Edge Audit has none beyond CPython. Fix flaky tests at their cause rather than retrying away failures. Report measured verification time, independent reproducibility status and unresolved checks. Stop when acceptance criteria are met; no extra standing job is required.
