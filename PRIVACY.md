# Publication Scope

This repository is a new, results-only export, not a copy of a working harness
or its Git history. Inputs are synthetic evaluation fixtures and two public
maths problems. Organisation names, order identifiers and document excerpts in
the synthetic tests are fictional, not customer or personal records.

Included fields are explicitly selected from the original records. They cover
prompts, request settings, final or interrupted answers, tool function names
and arguments, the fixed synthetic tool result, token counts, timing,
completion flags, manual judgments and aggregate memory measurements.

Excluded material includes credentials, environment files, service launchers,
model weights, binaries, machine/user paths, application data, conversations,
RAG collections, raw reasoning traces, runtime logs, generated tool-call IDs
and sleep-interrupted runs. The latter remain documented as exclusions.

The successful tool cases had a logging alias that appended follow-up messages
to the saved initial request. This export restores the initial two messages
and checks them against the original prompt hash. The tool response and final
answer are kept separately. No original local evidence was overwritten.

Before publication, the export was reviewed for personal data and checked with
Gitleaks plus targeted searches for local paths, contact details, credentials
and machine identifiers. These checks reduce risk; they are not a guarantee
against every possible sensitive-data pattern. The Git commit uses a generic
author identity rather than a personal email address. Repository ownership is
necessarily visible on GitHub.

File hashes are listed in `manifest.json`. This detects accidental changes; it
is not a digital signature or independent certification of the experiment.
