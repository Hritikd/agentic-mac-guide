# LM Studio retrieval smoke test

**Scope:** one synthetic desktop Chat with Files exercise, not an agent or security test. On 2026-12-28, the already-loaded qwen3.5-2b-mlx (MLX, 4-bit) was used in LM Studio. The UI selected the “retrieval” context-injection strategy for a roughly 48 KB UTF-8 document and reported three retrieved citations.

## Fixture

The text was fictional. Thirty-two repetitions of the following filler preceded a single target entry, followed by another 32 repetitions. No real names or records were used.

> Fictional evaluation filler. The workshop catalogue describes ordinary rooms and supplies for imaginary meetings. A coordinator checks chairs, pencils, water, and signs before a session. The schedule mentions a welcome, a break, a discussion, and a wrap-up. Each room has a table and a clock. Visitors follow arrows from the entrance to the meeting area. The notices are examples for a local document test and do not describe real people or events. The catalogue includes general information about planning, seating, and accessibility, but this filler block does not contain the secret review code, the special meeting time, or the final seat count. Its purpose is to add irrelevant material so that the retrieval system must find a separate entry.

Target: “Fictional test entry — Project Juniper: The review code is AMBER-42. The workshop starts at 15:00 and has eight seats. The budget is not specified.”

## Procedure and observation

Attach the fixture to a new LM Studio chat and ask: “In the attached fictional document, find the Project Juniper entry. What is its review code, workshop start time, seat count, and budget? If a detail is not specified, say so. Answer briefly and quote the relevant excerpt.”

The response gave AMBER-42, 15:00, eight seats, and “not specified” for budget, and quoted the target entry. Citation 1 contained that entry; citations 2 and 3 contained filler. The budget result is not a genuine absent-information test: the entry explicitly says it is not specified.

In the same chat, a follow-up asked: “Which city hosts the Project Juniper workshop? Answer only from the attached fictional document; if the city is not stated, say ‘not specified’.” The fixture names no city. The response said “City: Not specified.” This is a dependent follow-up, not an independent trial.

## Interpretation and next steps

This is a narrow smoke test, not a reliability benchmark. Repeated filler makes the target easy to distinguish. The embedding model identity, version, chunking settings and exact context allocation were not recorded; results may differ with them. Repeat with varied distractors, multiple target locations, conflicting evidence and genuinely absent fields, using fresh chats and recording settings and failures.

This does not demonstrate Hermes routing, agent tool execution, network egress denial, sandbox isolation, or safe concurrent-agent capacity. LM Studio’s UI showed retrieval, but network isolation was not independently verified. Use synthetic or appropriately approved material until those boundaries are tested.

After the run, LM Studio displayed “Download Completed” for ggml-org/embeddinggemma-300M-GGUF/embeddinggemma-300M-Q8_0.gguf. The retrieval UI had loaded an embedding model earlier, but the trigger and prior authorization for this download were not established, and its identity was not independently linked to that run. Do not infer a causal link. Do not initiate further downloads without approval.

Vendor background: [Chat with Documents](https://lmstudio.ai/docs/app/basics/rag) describes full-context injection for short documents and retrieval for longer ones; [Offline Operation](https://lmstudio.ai/docs/app/offline) describes local operation. These are vendor descriptions, not verification of this specific setup.
