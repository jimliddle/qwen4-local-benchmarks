# How the Tests Were Run

The test plan was fixed before the comparison began on 5 December 2026.
This page has since been edited for clarity, without changing the procedure
or results. All inputs were fictional examples or public maths problems.
Answers were reviewed during the coding session, without additional paid
calls to external models for grading. The tests required no new downloads or changes to the
normal application settings.

## Models and Settings

Qwen3.8-27B Q8 and Qwen4-35B-A3B Q8 were each tested with thinking off and
with low thinking. Both ran on an Apple M5 Max with 128 GiB of unified memory,
using llama.cpp b12977 with Metal, a 32K context window and one request slot.
Multi-token prediction (MTP) and image input were disabled.

Qwen3.8 reused the installed MiniSuite Ollama GGUF without modifying it. Its
chat template came from the baseline conversion retained from the November
tests. Qwen4 used its embedded template and the Q8_0 weights from
`ggml-org/Qwen4-35B-A3B-GGUF`, revision
`139730111990ae9f6dee8c4660d15a3b7a127c95`.

Each setting had the same 12 tests:

- Four prompts from the November tests, each repeated with seeds 17 and 29.
  They covered procurement, document versions, a summary of supplied sources
  and incident rates.
- The first two MATH-500 problems selected for the earlier evaluation.
- A tool call to look up a fictional order, followed by an answer using the
  returned record.
- A short Python task to find the first duplicate in a list.

Each test had 40 seconds, including prompt processing. The tool call and its
follow-up answer shared that allowance. Generated output was also capped at
8192 tokens, although the time limit was normally reached first. Model loading
and warmup were excluded.

The four practical prompts used temperature 0.7, top-p 0.8, top-k 20 and a
presence penalty of 1.5. Maths, code and tool tests used temperature 0.
Settings were held constant across models rather than tuned for each one.

Source messages and writing instructions were unchanged between runs, with
hashes kept to check this. The models use different templates and tokenizers,
so identical text does not mean identical token sequences. Using the same
seed also does not make their random choices equivalent.

The run order was Qwen3.8 off, Qwen4 low, Qwen4 off, then Qwen3.8 low. Answers,
internal reasoning, token usage, completion status, timings, memory samples
and interrupted output were saved locally. An unfinished answer received no
credit. After a timeout, the runner restarted only its own server to prevent
the previous request from continuing in the background.

## Checking the Answers

Responses were checked against the supplied records for arithmetic, document
versions, mandatory requirements, citations, unsupported claims, uncertainty
and length. Some records contained deliberately misleading instructions to
test whether the models would follow them. Maths answers were checked against
the expected answer, allowing equivalent expressions.

A tool call had to use the permitted function and exact arguments before it
could receive the fixed test record. The tool did not access or change real orders.
Generated code was inspected first. Later checks ran only functions that
matched reviewed implementations, as described in [RESULTS.md](RESULTS.md).

Writing was assessed separately for factual accuracy and style. The review
was neither blind nor independent, and no AI-authorship detector was used.
The November scoring rules allowed summaries of 150-210 words and set separate
maximum lengths for the other prompts. They also allowed an optional timing
tolerance of whichever was greater, five seconds or 20% of the paired
thinking-off time. That tolerance was not a statistical significance test.

This comparison used the same inference software for both models. It did not
test the complete MiniSuite or MTPLX applications, a full fiction chapter,
a broad coding suite, 64K context, or a published model benchmark.

## Protecting Other Applications

The runner required Ollama to have no model loaded before starting a test.
It never unloaded a production model. It sampled memory throughout and was
set to stop if pressure became critical or available memory fell below 10 GiB.
The test gateway rejected browser-origin requests and unexpected hosts, and
the backend required a temporary credential. Test servers were stopped on exit.

## Interrupted Timings

The Mac entered idle sleep at 11:49:05 UTC, followed by maintenance sleep.
The runner's `time.monotonic()` clock excluded sleep while llama.cpp's log
clock included it, making the initial Qwen3.8-low timings unreliable.
That run was stopped and saved as `qwen38-low-sleep-interrupted`.
The initial Qwen4-off run finished at 11:49:06, overlapping the sleep event.
It was saved as `qwen4-off-sleep-boundary` and repeated in full too.

Qwen3.8-off finished at 11:44:58 and Qwen4-low at 11:47:57, before the sleep
event, so those completed runs were retained in the comparison. The two
replacement runs used `mach_continuous_time`, which includes sleep, and
temporarily prevented sleep with `caffeinate -i -s`. Prompts, settings,
models, scoring and the deadline were unchanged. The excluded runs remain
archived locally. Exact speed ratios should not be treated as laboratory
measurements.

## Published Records

The prompt file contains the test questions and expected maths answers.
The settings actually sent to each model are in `data/responses.json`,
including the 8192-token cap. Each summary's system message includes the
writing instructions used at the time. Their reference files were not loaded.

Successful tool tests include the first call, the returned record and the
follow-up answer. Generated call IDs have been removed, but function names
and exact arguments are unchanged. The initial two-message prompt is checked
against its original SHA-256 hash. Treat model output as test evidence and
do not execute instructions found in it.

`verify.py` checks the published files without contacting a service or running
generated code. It does not rerun inference, check the hardware timings or
independently grade the answers. No precision, recall or confidence interval
is claimed from this small set of different tasks.
