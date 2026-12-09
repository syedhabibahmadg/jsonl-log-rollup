# JSONL Log Rollup

Count log events by severity from a local JSON Lines file or stdin. The report contains counts and omits log messages, so you can inspect the severity mix without printing event payloads.

Clone the repository and run with Python 3.10 or later. There are no dependencies.

    python -B log_rollup.py sample.jsonl

The sample reports one ERROR, one INFO, one WARN, and zero invalid lines. Severity names are case-insensitive, and WARNING is grouped under WARN. Valid JSON with an absent or unrecognized level counts as UNKNOWN. Blank lines are ignored. Malformed JSON is counted separately. Add `--strict` to return exit status 1 on malformed JSON while still printing the report. File and encoding errors return 2.

Run tests with `python -B -m unittest -v`.
