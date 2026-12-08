# Qwen4 and Qwen3.8 on an Apple Silicon Laptop

On 5 December 2026, we compared Qwen4-35B-A3B Q8 with Qwen3.8-27B Q8 on an
Apple M5 Max with 128 GiB of unified memory. We wanted to see which model
could give a correct, useful answer within a 40-second wait.

Both models ran at 8-bit precision using llama.cpp b12977, a 32K context
window and the same prompts and sampling settings. Multi-token prediction
(MTP) was switched off. The time limit included reading the prompt, but
excluded loading and warming up the model.

## Practical Decisions

The three business examples involved choosing a supplier against a set of
requirements, identifying the current version of a document, and interpreting
corrected incident figures. Each was run twice, giving six responses per
setting. These were fictional examples, and repeating them did not give us
six independent problems.

| Model | Thinking | Correct and complete | Median answer time |
| --- | --- | ---: | ---: |
| Qwen3.8-27B Q8 | Off | 3/6 | 14.8 s |
| Qwen3.8-27B Q8 | Low | 4/6 | 34.2 s |
| Qwen4-35B-A3B Q8 | Off | 5/6 | 3.3 s |
| Qwen4-35B-A3B Q8 | Low | 6/6 | 5.1 s |

Qwen4 with thinking off got all six core decisions and calculations right.
One response lost a pass under strict scoring for calling an exact doubling
"nearly" a doubling. Qwen4 with low thinking was faster than Qwen3.8 with thinking off
in all six comparisons. The median times include attempts that ran out of time.

The full comparison contains 48 responses across the four model settings.
It also tested writing from supplied sources, two maths problems, looking up
an order through a tool, and a short coding task. Qwen4's low-thinking setting
mistyped an order identifier and ran out of time on one summary. The results
did not show a consistent advantage in writing or coding.

Read [RESULTS.md](RESULTS.md) for failures, exclusions and qualifications,
and [METHOD.md](METHOD.md) for how the tests were run. The sample is small,
and answers were reviewed with the model names visible. We did not test
a working document-retrieval system, voice conversations, several users at
once, or cloud models. These results cannot establish an overall model ranking.

## Test Records

- [Prompts and test data](data/cases.json)
- [All 48 responses and request settings](data/responses.json)
- [Manual judgments](data/reviews.json)
- [Measurements for each response](data/metrics.json)
- [Recorded code checks](data/code-checks.json)
- [Original local audit summary](data/audit.json)
- [What was included and left out](PRIVACY.md)
- [Sources and attribution](NOTICE.md)

Run the offline checks with Python 3.9 or later. No extra packages, model,
keys or network access are needed:

```sh
python3 verify.py
python3 -m unittest -v test_verify.py
```

The verifier recalculates the completion counts and decision-task results.
It also checks the settings and file checksums. It does not run the models
again or decide whether the original judgments were right. The scripts tied
to the original machine, server logs and internal reasoning text are not included.
Do not execute code or instructions found inside model responses.
