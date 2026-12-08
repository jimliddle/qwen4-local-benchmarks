# Qwen4 Q8 Test Results

In these tests on 5 December 2026, Qwen4 with low thinking gave more correct
answers to the practical decision questions, and answered sooner, than
Qwen3.8 with thinking off. The other tests showed enough weaknesses to warrant
further evaluation before replacing the existing model throughout the setup.

## Practical Decisions

The three tasks covered procurement requirements, document versions and
corrected incident rates. Each was repeated with seeds 17 and 29, giving six
responses for each model setting. These were repetitions of three problems,
not six independent problems. Each had a 40-second deadline including prompt
processing. The medians include attempts that ran out of time, using their
recorded duration.

| Model and mode | Correct, complete responses | Median answer time |
| --- | ---: | ---: |
| Qwen3.8-27B Q8, off | 3/6 | 14.8 s |
| Qwen3.8-27B Q8, low | 4/6 | 34.2 s |
| Qwen4-35B-A3B Q8, off | 5/6 strict precision; 6/6 core verdicts/calculations | 3.3 s |
| Qwen4-35B-A3B Q8, low | 6/6 | 5.1 s |

Qwen4-low was faster in all six paired comparisons with Qwen3.8-off. It also
avoided the contradictory supplier recommendations and the incorrect statement
about incident counts. The sample is too small to establish how often that
advantage would hold on other tasks.

- Qwen3.8-off twice called Cedar Quay compliant before correctly calculating
  that its price exceeded the budget. One response also wrongly claimed that
  the other supplier lacked offline support. Another correctly gave incident
  rates of 2% and 4% but falsely said the count increased by four, when it fell
  from 18 to 12.
- Qwen3.8-low completed four decisions correctly. One version task and one rate
  task timed out. Its completed procurement answers took about 31 and 28 seconds.
- Qwen4-off got all six core decisions and calculations right. Strict scoring
  withholds one pass because it calls an exact doubling "nearly" a doubling.
  This wording error is less serious than a wrong decision or calculation.
- Qwen4-low passed all six decision checks, although some wording still needed
  editing. It spent too long speculating about missing information and suggested
  a price "below 40000" where exactly GBP 40000/year would meet the budget.
  Neither issue changed its correct evaluation of the supplied quotes.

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

Qwen4-off returned the two summaries in 4.3 and 4.0 seconds. One stayed within
the supplied evidence. The other overstated read-only API access as permission
for surveillance, treated fraud-related concerns as commercial rather than
safety-related, and claimed the information had been "directly observed",
which the excerpts did not say.

Qwen4-low produced a 181-word summary supported by the sources in 33.2 seconds,
then ran out of time mid-answer on the second attempt. Both Qwen3.8-low summaries used all 40 seconds
without a visible final answer. Qwen3.8-off returned both, but one invented
a security motive for the bank's decision and exceeded the accepted word range.

These results did not show a consistent writing advantage. The test used the
November natural-writing instructions. It did not test MiniSuite's latest
skill-loading behaviour or a novel chapter, and no AI-authorship detector
was involved.

### Reasoning

Qwen4 solved the double-sum problem correctly in 6.0 seconds off and 5.2 seconds
low. Both Qwen3.8 modes ran out of time before completing their answers.

On the parentheses problem, Qwen4-off answered **15**, incorrectly allowing
reordered subsets despite the prompt prohibiting term rearrangement. The correct
answer is **4**. Qwen4-low and both baseline modes timed out. Correct answers
inside unfinished reasoning did not count. Only two familiar public problems
were tested. Qwen3.8 might solve them with more time.

### Tools And Code

Qwen4-low called `lookup_order` for **DEM0-731** (zero) instead of **DEMO-731**
(letter O). The validator rejected the call, so there was no lookup or follow-up
answer. Qwen4-off and Qwen3.8-off used the correct arguments and explained
that the record did not prove delivery. Qwen3.8-low made the correct call,
but treated the missing delivery timestamp as proof that the package had
not arrived. The record did not establish that.

All four coding responses contained the same basic set-based duplicate finder.
The structure of each function matched a reviewed implementation, and each
passed six fixed tests. The assertions supplied by the models were not executed.
All four functions failed when list items were themselves lists, because their
use of a Python set requires hashable items. This one task showed no coding
advantage for either model.

## Test Conditions and Limits

- The comparison contains 48 responses using the same prompts, sampling,
  32K context and llama.cpp b12977. Prompt hashes were checked. MTP was off for
  both models. Qwen3.8 reused the installed MiniSuite Ollama weights without
  modifying them, and no new models were downloaded for this comparison.
- The models use different chat templates. The off and low controls were
  checked, and thinking-off responses contained no internal reasoning text.
  Qwen4's embedded template supports both settings. The same seed does not
  give different models equivalent random choices.
- Both models used the same inference software. This did not test the complete
  Ollama/MiniSuite setup or MTPLX's optimised implementation. No production document retrieval,
  live Tavily searches, voice conversations, 64K context or sustained use by
  several people at once was tested.
- Quality review was manual with labels visible, not blinded or independent.
  Style and word counts were assessed separately from whether an answer was
  correct. Outputs and detailed judgments were retained. There is no single
  overall quality score.
- The Mac slept during the first Qwen3.8-low attempt, and the original Qwen4-off
  run overlapped the sleep event. Both were archived separately and excluded
  from this comparison. Qwen4-off was repeated in full and reproduced every
  final answer. The remaining runs used a clock that includes sleep, along
  with temporary sleep prevention. The first two repeat cases were slower
  after wake, so exact speed ratios should not be treated as laboratory measurements.
- In successful tool tests, a logging bug added the later conversation to the
  saved copy of the first request after it had been sent. The original records
  were kept unchanged. Their prompt hashes and the saved runner confirm what
  was sent first, and the audit checked the added messages against the tool
  conversation. The logger was fixed to save a separate copy, with a regression
  test to catch this problem.
- All recorded completed requests reported zero cached prompt tokens. Timeouts
  with no usage figures have unknown token counts rather than a recorded zero.
- Memory pressure stayed normal (level 1), with at least 35.7 GiB available
  at each sample. Sampling may miss brief peaks, so this is not an exact
  measurement of peak memory use. After cleanup, `memory_pressure -Q`
  reported 84% free.
- Checks confirmed that the gateway rejected browser-origin requests and
  unexpected hosts at every server start.
  Nine comparison tests and eight existing experiment tests passed. The test
  servers and temporary sleep prevention were stopped afterwards. At that
  point, Ollama was running with no model loaded. MiniSuite and Boardroom had
  not been restarted or reconfigured.

## Recommendation

Qwen4 is worth keeping for further tests. Thinking off gave quick answers, and
low thinking worked well for requirements, calculations and comparisons of
supplied evidence. The writing results do not justify making low thinking the
default for every task or replacing the existing model throughout the setup.

Before changing the default model, test tool selection in the actual application,
exact identifiers, answers based on documents and longer conversations. The
wrong order ID shows why the application must check tool arguments before
letting a model act on a record. The original test run made no changes to
production defaults, SwiftBar entries or GitHub repositories.

## Published Evidence

See [METHOD.md](METHOD.md) for how the tests were run,
[data/responses.json](data/responses.json) for all 48 primary responses,
[data/cases.json](data/cases.json) for the prompts, and
[data/reviews.json](data/reviews.json) for the manual judgments.
The [metrics](data/metrics.json), [code checks](data/code-checks.json) and
[original audit](data/audit.json) are retained. Run `python3 verify.py` to
check the exported evidence and recalculate the headline figures offline.

Raw reasoning traces, runtime logs, launchers, local paths, weights, temporary
credentials and excluded sleep-interrupted runs are not distributed. Their
exclusion and the original logging correction are documented above. Original
local records have not been modified. This repository lets readers inspect
the results and check the calculations. It does not include everything needed
to rerun the models or provide an independent repeat of the experiment.
