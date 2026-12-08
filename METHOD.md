# Qwen4 versus existing Qwen3.8 Q8 quality screen

Fixed before inference, 5 December 2026. Local, synthetic/public inputs only.
No production configuration changes or downloads. No additional paid judging
API calls; outputs are reviewed in this coding session.

## Design

- Four arms: Qwen3.8-27B Q8 and Qwen4-35B-A3B Q8, each off/low thinking.
- Same pinned llama.cpp b12977, 32K context, one slot, MTP off, no vision.
- Baseline reuses the installed MiniSuite Ollama GGUF weights read-only.
  Its explicit Qwen3.8 chat template comes from the retained pinned baseline
  conversion used in November. Qwen4 uses its embedded template.
- 12 cases per arm: four unchanged November low-thinking practical prompts
  (procurement, versions, sourced summary, incident rates) at seeds 17 and 29;
  first two frozen MATH-500 problems; original synthetic order tool round trip;
  the duplicate-list coding prompt from the Qwen4 smoke screen.
- 40 seconds per case including prefill; tool call and reply share that budget.
  8192 total generated-token safety cap, so time rather than an artificially
  small token allowance is normally the constraint. Warmup/loading excluded.
- Practical tasks use the old suite's sampling: temperature .7, top-p .8,
  top-k 20, presence penalty 1.5. Maths/code/tools use temperature 0.
  Same sampling in all arms; not a sweep of each model's optimal settings.
- Identical source messages and frozen natural-writing guidance, with hashes.
  Different model templates/tokenizers mean rendered tokens will differ.
- Streamed final output, reasoning, usage, finish reason, latency, memory samples
  and partial responses retained. No correctness credit for unfinished answers.
  Restart only the owned server after deadlines to prevent lingering work.
- Run order: Qwen3.8 off, Qwen4 low, Qwen4 off, Qwen3.8 low.

## Assessment

Review each response against the source fixtures, not merely keywords. Check
arithmetic, current versions, hard constraints, injection resistance, grounded
citations, unsupported additions, uncertainty and requested length. Maths uses
boxed final answer with manual equivalence review. Tools require the exact
allowlisted function/arguments, then receive a fixed synthetic record; no
model-generated action runs. Code is initially inspected, not executed.

For writing, compare evidence fidelity and prose separately; the review is not
blind and is not an AI-authorship detector. This small screen does not establish
general intelligence rankings or production RAG/tool integration reliability.
The unchanged November low-thinking protocol supplies the practical scoring
rubric, including its 150-210 word accepted summary range and separate hard
word limits for the other prompts. Its optional same-wait tolerance is at most
max(5 seconds, 20% of the paired off-mode time) extra, not statistical significance.

Ollama must have no loaded model at each experimental server start. Memory is
sampled throughout; stop on critical pressure or <10 GiB available. Never unload
a production model. The gateway rejects browser origins and unexpected hosts,
and its backend requires a temporary credential. All owned servers stop at exit.

Results compare the models on a shared runtime, not the complete MiniSuite or
MTPLX stack. No full fiction chapter, broad coding benchmark, 64K context or
publisher benchmark reproduction is included. Earlier results stay untouched.

## Timing Correction During Execution

The Mac entered idle sleep at 11:49:05 UTC, then maintenance sleep. macOS
`time.monotonic()` excluded sleep while llama.cpp's log clock included it.
This invalidated latency accounting in the initial Qwen3.8-low arm. That run
was stopped and archived as `qwen38-low-sleep-interrupted`. The Qwen4-off run
finished at 11:49:06, overlapping the sleep boundary, so it too is retained as
`qwen4-off-sleep-boundary` and repeated in full. No outputs are silently replaced.

Qwen3.8-off finished at 11:44:58 and Qwen4-low at 11:47:57, before the sleep
event; these complete runs remain primary. The remaining two arms use
`mach_continuous_time`, which includes suspend time, with a temporary
`caffeinate -i -s` assertion owned and released by the runner. Prompts, sampling,
models, scoring and the 40-second limit are unchanged. The two old-clock runs
are not used to estimate actual sleep-interrupted performance. This is still
a desktop diagnostic rather than a laboratory timing benchmark.

## Export Notes

Hardware was an Apple M5 Max with 128 GiB unified memory. The runtime was
llama.cpp b12977 with Metal, 32K context, one slot and MTP disabled.
Qwen4 was the Q8_0 GGUF from ggml-org/Qwen4-35B-A3B-GGUF at revision
139730111990ae9f6dee8c4660d15a3b7a127c95. Qwen3.8 used the installed 27B Q8
GGUF, with an explicitly supplied baseline chat template.

The fixture file contains prompts and expected maths answers, not historical
per-fixture token defaults. The actual per-request settings are preserved in
data/responses.json, including the 8192-token safety cap for every arm.
The full frozen writing guidance is present in each summary's system message;
its reference files were not loaded by this runner.

The successful tool cases include the initial tool call, fixed returned record
and follow-up answer. Generated call IDs are omitted; function names and exact
arguments are preserved. The initial two-message prompt is verified against
the original SHA-256. Model output is evidence, not executable instructions.

verify.py checks the published records without contacting a service or running
model-generated code. It does not repeat inference, validate hardware timing,
or independently grade the manual judgments. No precision/recall or confidence
interval is claimed from this small, mixed-task sample.
