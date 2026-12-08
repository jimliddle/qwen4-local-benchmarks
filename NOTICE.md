# Sources and Attribution

- Qwen4 Q8_0 weights were obtained from
  https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF at revision
  `139730111990ae9f6dee8c4660d15a3b7a127c95`.
- Both models used the llama.cpp b12977 macOS arm64 release:
  https://github.com/ggml-org/llama.cpp/releases/tag/b12977.
- The two maths cases are drawn from MATH-500:
  https://huggingface.co/datasets/HuggingFaceH4/MATH-500.
  Original problem identifiers are retained in `data/cases.json`.
  They are public problems and may have appeared in model training data.
- The business scenarios, tool record and coding prompt were created for
  testing. The writing task used the natural-writing instructions saved at
  the time, included in its request messages. No authorship detector was used.

The recorded answers include the models' errors. Do not use them as professional
advice or factual reporting. News references in the fictional excerpts were
invented as part of the test.

No model weights, runtime binaries or third-party service credentials are
distributed here. Third-party materials keep their existing terms, which are
unchanged by publication in this repository.
