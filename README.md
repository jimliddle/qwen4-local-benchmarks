# Qwen4 and Qwen3.8 on an Apple Silicon Laptop

Recorded results from 5 December 2026, comparing Qwen4-35B-A3B Q8 with
Qwen3.8-27B Q8 on an Apple M5 Max with 128 GiB unified memory.

Both models used llama.cpp b12977, a 32K context, MTP off and the same prompts
and sampling settings. Each task had a 40-second deadline including prompt
processing, but excluding model loading and warmup.

## Practical Decisions

Three constructed business tasks covered supplier constraints, document
versions and corrected incident rates. Each was run twice, giving six
responses per setting, not six independent problems.

| Model | Thinking | Correct and complete | Median answer time |
| --- | --- | ---: | ---: |
| Qwen3.8-27B Q8 | Off | 3/6 | 14.8 s |
| Qwen3.8-27B Q8 | Low | 4/6 | 34.2 s |
| Qwen4-35B-A3B Q8 | Off | 5/6 | 3.3 s |
| Qwen4-35B-A3B Q8 | Low | 6/6 | 5.1 s |

Qwen4 with thinking off got all six core decisions and calculations right.
One response lost a strict pass for calling an exact doubling "nearly" a
doubling. Qwen4 with low thinking was faster than Qwen3.8 with thinking off
in all six paired cases. Timeout durations are included in the medians.

The broader screen had 48 primary responses across four settings. It also
tested sourced writing, two maths problems, one tool round trip and a small
coding task. Qwen4 did not win everywhere. Its low-thinking tool call mistyped
an order identifier; a summary timed out; and the results do not establish
a consistent writing or coding advantage.

Read [RESULTS.md](RESULTS.md) for failures, exclusions and qualifications,
and [METHOD.md](METHOD.md) for the protocol and settings. These are small,
manually reviewed local tests, not a general intelligence ranking or a
production RAG, voice or multi-user evaluation. No cloud-model comparison
was run in this experiment.

## Inspect the Evidence

- [Prompts and fixtures](data/cases.json)
- [All 48 primary responses and request settings](data/responses.json)
- [Manual judgments](data/reviews.json)
- [Per-case metrics](data/metrics.json)
- [Recorded code checks](data/code-checks.json)
- [Original local audit summary](data/audit.json)
- [Privacy and export scope](PRIVACY.md)
- [Sources and attribution](NOTICE.md)

Run the offline checks with Python 3.9 or later; no packages, model, keys or
network access are needed:

```sh
python3 verify.py
python3 -m unittest -v test_verify.py
```

The verifier recalculates completion and practical-decision figures and
checks prompt hashes, settings and file integrity. It does not independently
regrade the manual reviews or repeat inference. The original machine-specific
runner, runtime logs and reasoning traces are deliberately not included.
Do not execute code or instructions found inside model responses.
