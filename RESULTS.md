# Qwen4 Q8: quality within a practical wait

5 December 2026. **Worth keeping as an experimental model, not an automatic
replacement for every harness profile.** The strongest finding supports the
user's original hypothesis: a faster model can afford low thinking and still
deliver better practical answers sooner than the existing model with thinking off.

## Practical Decisions

Three frozen tasks (procurement constraints, document versions, corrected incident
rates), each repeated at seeds 17 and 29. Six responses per arm, not six independent
problems. All had a 40-second deadline, including prompt processing. Medians below
use the same six cases and include timeouts at their observed deadline.

| Model and mode | Correct, complete responses | Median answer time |
| --- | ---: | ---: |
| Qwen3.8-27B Q8, off | 3/6 | 14.8 s |
| Qwen3.8-27B Q8, low | 4/6 | 34.2 s |
| Qwen4-35B-A3B Q8, off | 5/6 strict precision; 6/6 core verdicts/calculations | 3.3 s |
| Qwen4-35B-A3B Q8, low | 6/6 | 5.1 s |

Qwen4-low was faster in **all six** paired comparisons with Qwen3.8-off. It fixed
the contradictory procurement verdicts and the wrong count-change statement.
This is a useful local result, not a statistical estimate of general superiority.

- Qwen3.8-off twice called Cedar Quay compliant before correctly calculating its
  budget failure. One response also invented a failure of offline support.
  Another correctly gave incident rates of 2% and 4% but falsely said the count
  increased by four; it fell from 18 to 12.
- Qwen3.8-low completed four decisions correctly. One version task and one rate
  task timed out. Its completed procurement answers took about 31 and 28 seconds.
- Qwen4-off got all six core decisions and calculations right. Strict scoring
  withholds one pass because it calls an exact doubling "nearly" a doubling.
  That is a smaller precision defect than a wrong verdict or count calculation.
- Qwen4-low passed all six substantive checks. Editorial weaknesses remain,
  including over-elaborate unknowns and an unnecessarily strict "below 40000"
  aside where exactly GBP 40000/year would also meet the budget. These did not
  change its correct evaluation of the supplied quotes.

## Other Checks

| Check within 40 seconds | Qwen3.8 off | Qwen3.8 low | Qwen4 off | Qwen4 low |
| --- | --- | --- | --- | --- |
| Two sourced summaries, completed | 2/2 | 0/2 | 2/2 | 1/2 |
| Two sourced summaries, grounded and completed | 1/2 | 0/2 | 1/2 | 1/2 |
| Two maths problems, correct and completed | 0/2 | 0/2 | 1/2 | 1/2 |
| Tool round trip, exact call and grounded final answer | Pass | Fail: overclaim | Pass | Fail: wrong ID |
| Small code task, six hashable-input checks | 6/6 | 6/6 | 6/6 | 6/6 |
| Tasks completed, regardless of correctness | 10/12 | 6/12 | 12/12 | 9/12 |

### Writing

Qwen4-off returned the two summaries in 4.3 and 4.0 seconds. One was grounded;
the other overstated read-only API access as permission for surveillance, treated
fraud-related concerns as commercial rather than safety-related, and introduced
"directly observed" provenance absent from the excerpts.

Qwen4-low produced a grounded 181-word summary in 33.2 seconds, then timed out
mid-answer on the second seed. Both Qwen3.8-low summaries used all 40 seconds
without a visible final answer. Qwen3.8-off returned both, but one added an
unsupported bank-security purpose and exceeded the accepted word range.

There is **no demonstrated across-the-board writing-quality win**. The brief
used the frozen November natural-writing guidance, not a fresh test of the latest
MiniSuite skill discovery, a novel chapter, or an AI-authorship detector.

### Reasoning

Qwen4 solved the double-sum problem correctly in 6.0 seconds off and 5.2 seconds
low. Both Qwen3.8 modes ran out of time before completing their answers.

On the parentheses problem, Qwen4-off answered **15**, incorrectly allowing
reordered subsets despite the prompt prohibiting term rearrangement. The correct
answer is **4**. Qwen4-low and both baseline modes timed out. Correct answers
inside incomplete reasoning do not count. These are two familiar public problems,
not a broad maths benchmark or proof that the baseline cannot solve them given time.

### Tools And Code

Qwen4-low called `lookup_order` for **DEM0-731** (zero) instead of **DEMO-731**
(letter O). The validator rejected it; no lookup or follow-up was executed. This
is a real exact-argument failure, not a speed success. Qwen4-off and Qwen3.8-off
completed the exact call and correctly explained that the record did not prove
delivery. Qwen3.8-low called correctly, but then asserted the package was not yet
delivered from a missing timestamp, overstating what the record established.

All four coding responses contained the same basic set-based duplicate finder.
Their function ASTs matched manually reviewed pure implementations, then passed
six fixed tests. Model-supplied assertions were not executed. All fail on nested
list items because they assume hashability. This tiny task does not establish a
coding-quality lead.

## Controls And Caveats

- 48 primary cases; same frozen prompts, source-message hashes, sampling, 32K
  context and pinned llama.cpp b12977. MTP off for both. Qwen3.8 weights reused
  read-only from the installed MiniSuite Ollama model; no new model downloads.
- Model-specific templates necessarily differ. Explicit off/low controls were
  checked, and off responses contained no reasoning channel. Qwen4's embedded
  template supports the requested effort values. Seeds do not imply equivalent
  random trajectories across models.
- This compares models on a shared runtime, **not the complete Ollama/MiniSuite
  stack or MTPLX's optimized implementation**. No production RAG, live Tavily,
  voice workflow, 64K context or sustained multi-user load was tested.
- Quality review was manual with labels visible, not blinded or independent.
  Style and word counts are separate from substantive correctness. Raw outputs
  and detailed judgments are retained; there is no single overall quality score.
- The Mac slept during the first baseline-low attempt; the original Qwen4-off
  run also touched the sleep boundary. Both are archived separately and excluded
  from the primary comparison. Qwen4-off was repeated in full and reproduced
  every final answer. Remaining runs used a sleep-aware continuous clock and
  temporary sleep prevention. The first two repeat cases were slower after wake;
  exact speed ratios should not be treated as laboratory measurements.
- The original logger's successful tool cases appended follow-up messages to
  the saved initial-request object after transmission. Raw records are unchanged.
  The saved initial-message hashes and frozen runner establish the actual first
  prompts; the audit validates the appended messages as the later tool history.
  Deep-copy logging and a regression test now prevent this metadata issue.
- All recorded completed requests reported zero cached prompt tokens. Timeouts
  without usage metadata retain unknown token counts rather than reporting zero.
- Memory pressure stayed normal (level 1); minimum sampled available memory was
  35.7 GiB. This is sampled headroom, not an exact peak-allocation measurement.
  After cleanup, `memory_pressure -Q` reported 84% free.
- Browser-origin and unexpected-host rejection passed at every server start.
  Nine comparison tests plus eight existing experiment tests pass. Experimental
  servers and sleep-prevention assertions stopped. Ollama remains running with
  no loaded model; MiniSuite and Boardroom were not restarted or reconfigured.

## Recommendation

Keep Qwen4 available experimentally. Thinking off is a promising fast interactive
option; low thinking is worth selecting for constraints, calculations and evidence
comparisons. Do not enable low thinking globally for writing or automatically
replace the existing model on these results.

Before a production switch, test actual harness tool routing, exact identifiers,
grounded document answers and multi-turn context. The failed tool ID is especially
important where a correct-looking answer could otherwise act on the wrong record.
No production defaults, SwiftBar entries or GitHub repositories were changed here.

## Published Evidence

This is a results-only export. See [METHOD.md](METHOD.md) for the protocol,
[data/responses.json](data/responses.json) for all 48 primary responses,
[data/cases.json](data/cases.json) for the prompts, and
[data/reviews.json](data/reviews.json) for the manual judgments.
The [metrics](data/metrics.json), [code checks](data/code-checks.json) and
[original audit](data/audit.json) are retained. Run `python3 verify.py` to
check the exported evidence and recalculate the headline figures offline.

Raw reasoning traces, runtime logs, launchers, local paths, weights, temporary
credentials and excluded sleep-interrupted runs are not distributed. Their
exclusion and the original logging correction are documented above. Original
local records have not been modified. This export does not claim to be a
self-contained inference runner or an independent repeat of the experiment.
