# What Was Published

This repository was created from selected benchmark files, with no application
data or earlier Git history. The tests used fictional examples and two public
maths problems. Organisation names, order identifiers and document excerpts
in those examples do not refer to customers or personal records.

The published records contain prompts, settings, completed or interrupted
answers, tool function names and arguments, and the fixed test record returned
by the tool. They also include timings, token counts, completion status,
review notes and memory measurements.

Credentials, environment files, service launchers, model weights, binaries,
local user paths, personal conversations and document collections were left
out. Server logs, internal reasoning text and generated tool-call IDs were
also excluded. The runs affected by sleep are documented but not distributed.

A logging bug in the successful tool tests added later messages to the saved
copy of the initial request. The published copy restores the original two
messages, checked against their saved hash. The tool result and follow-up
answer are kept separately. The original local records were not overwritten.

The checksums in `manifest.json` let readers check whether files have changed.
They do not provide a digital signature or independent verification of the tests.
