# buildkite-test-collector subtest bug reproduction

Minimal reproduction of [buildkite/test-collector-python#93](https://github.com/buildkite/test-collector-python/issues/93): the Buildkite test collector silently reports pytest subtest failures as "passed" in the JSON output used by `bktec` for retries, muting, and analytics.

## The bug

When using pytest 9.0+ built-in subtests, `SubtestReport` objects share the parent test's `nodeid`. The collector's `update_test_result()` overwrites `self.in_flight[nodeid]` on each report. The parent test's final call-phase report arrives with `outcome="passed"` (the subtest context manager swallows exceptions), overwriting any prior subtest failure.

**Result: 10/10 tests with subtest failures are silently reported as "passed".**

## Setup

Requires [uv](https://docs.astral.sh/uv/) and Python 3.11+.

```bash
git clone https://github.com/altana-ai/bktec-subtest-repro.git
cd bktec-subtest-repro
uv sync
```

## Reproduce

```bash
# Run all 14 permutations with the collector's --json output
uv run pytest test_permutations.py --json=results.json -v

# Check what the collector wrote
python3 -c "
import json
with open('results.json') as f:
    for e in json.load(f):
        print(f'{e[\"name\"]:45s} result={e[\"result\"]:8s}')
"
```

### Expected output
Tests with subtest failures should show `result=failed`.

### Actual output (buildkite-test-collector 1.3.1)
```
test_all_subtests_pass                        result=passed     (correct)
test_first_fails_rest_pass                    result=passed     BUG - should be failed
test_last_fails_rest_pass                     result=passed     BUG - should be failed
test_middle_fails                             result=passed     BUG - should be failed
test_all_subtests_fail                        result=passed     BUG - should be failed
test_single_subtest_passes                    result=passed     (correct)
test_single_subtest_fails                     result=passed     BUG - should be failed
test_code_outside_subtests_passes             result=passed     BUG - should be failed
test_code_outside_subtests_fails              result=failed     (correct - failure outside subtest)
test_no_subtests_passes                       result=passed     (correct)
test_no_subtests_fails                        result=failed     (correct - no subtests)
test_subtests_with_kwargs                     result=passed     BUG - should be failed
test_subtests_msg_and_kwargs                  result=passed     BUG - should be failed
test_many_subtests_one_failure                result=passed     BUG - should be failed
test_subtest_no_msg                           result=passed     BUG - should be failed
```

## Test to validate a fix

To test a patched version of the collector, override the dependency source:

```bash
# Add to pyproject.toml:
# [tool.uv.sources]
# buildkite-test-collector = { path = "/path/to/patched/test-collector-python" }

uv sync
uv run pytest test_permutations.py --json=results_patched.json -v
```

All 10 previously-broken tests should show `result=failed` with the correct `failure_reason`.

## Test permutations

| # | Test | What it covers |
|---|------|---------------|
| 1 | `test_all_subtests_pass` | Baseline: all pass |
| 2 | `test_first_fails_rest_pass` | First subtest fails |
| 3 | `test_last_fails_rest_pass` | Last subtest fails |
| 4 | `test_middle_fails` | Middle subtest fails |
| 5 | `test_all_subtests_fail` | All subtests fail |
| 6 | `test_single_subtest_passes` | Single passing subtest |
| 7 | `test_single_subtest_fails` | Single failing subtest |
| 8 | `test_code_outside_subtests_passes` | Code outside passes, subtest fails |
| 9 | `test_code_outside_subtests_fails` | Failure outside subtest context |
| 10 | `test_no_subtests_passes/fails` | No subtests (baseline) |
| 11 | `test_subtests_with_kwargs` | kwargs-only subtests |
| 12 | `test_subtests_msg_and_kwargs` | Both msg and kwargs |
| 13 | `test_many_subtests_one_failure` | 10 subtests, 1 fails |
| 14 | `test_subtest_no_msg` | No msg or kwargs |

## Environment

- Python 3.11+
- pytest 9.0.2
- buildkite-test-collector 1.3.1
