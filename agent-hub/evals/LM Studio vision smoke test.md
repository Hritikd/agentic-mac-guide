# LM Studio vision smoke test

Status: one synthetic GUI run, partial pass. This is not an agent or isolation test.

## Fixture and procedure

A synthetic image showed “FICTIONAL CARGO”, “CODE: MINT-73”, “GATE: B6” and “BOXES: 4”. It contained no city. The screenshot also contained a cursor and caret. The image was attached directly in a fresh LM Studio chat; js-code-sandbox and rag-v1 integrations were off. The already-loaded qwen3.5-2b-mlx was used without changing its settings.

Prompt: “Read the code, gate and box count from the attached fictional image. If a city is shown, report it; otherwise say ‘not shown’. Use only the image.”

## Observed result

The model returned “FICTIONAL CARGO CODE: MINT-73 GATE: B6 BOXES: 4”. Those three values matched the image, but the response omitted the requested city field instead of saying “not shown”. The full instruction therefore failed. This is one example, not a reliability benchmark.

The Mac's Activity Monitor showed green pressure before, during a point in prompt processing, and immediately after the run. A point-in-time reading does not establish capacity for larger contexts or concurrent agents.

## Boundaries and next evaluation

This GUI result does not establish Hermes routing, agent tool use, network denial, sandboxing, or multi-agent capacity. For repeat tests, use only synthetic images, record the exact prompt and output, score each requested field including absent information, and include varied layouts and negative cases. Stop for yellow or red memory pressure, worsening swap activity or lag. Do not initiate downloads or change context settings without authorization and a safe capacity assessment.

See [Hermes LM Studio readiness](Hermes%20LM%20Studio%20readiness.md) and [LM Studio retrieval smoke test](LM%20Studio%20retrieval%20smoke%20test.md) for distinct preflight and retrieval evidence.
