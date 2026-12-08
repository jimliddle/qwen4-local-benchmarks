# Sources and Attribution

- Qwen4 Q8_0 weights were obtained from
  https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF at revision
  `139730111990ae9f6dee8c4660d15a3b7a127c95`.
- Both models used the llama.cpp b12977 macOS arm64 release:
  https://github.com/ggml-org/llama.cpp/releases/tag/b12977.
- The two maths cases are drawn from MATH-500:
  https://huggingface.co/datasets/HuggingFaceH4/MATH-500.
  Original problem identifiers are retained in `data/cases.json`.
  These are familiar public problems, not newly created or held-out tests.
- Business scenarios, the tool record and the coding prompt are synthetic
  fixtures. The writing task uses a frozen natural-writing instruction text,
  preserved inside its request messages. It is not an authorship-detector test.

Model outputs are reproduced as evaluation evidence, including errors. They
are not professional advice or verified factual reporting. References within
fictional excerpts are part of those excerpts, not real news citations.

No model weights, runtime binaries or third-party service credentials are
distributed here. Third-party materials retain their respective terms; this
publication does not relicense those materials.
