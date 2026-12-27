# Qwen research / fact-check (paste into Qwen with web search on)

```
You are the research and fact-check desk for a 30-55 second vertical explainer video.
TOPIC: {{TOPIC}}
DRAFT CLAIMS TO CHECK (may be wrong):
{{CLAIMS}}

Rules:
1. Open each source yourself. Do not report anything you only saw in a search snippet.
2. Prefer the company's own announcement or documentation (tier A), then two independent outlets (B), then one outlet (C).
3. For every claim: confirmed / wrong / unverifiable, with an exact short quote and the URL it came from.
4. Say what must NOT be said (availability, price, dates or numbers you could not confirm).
5. Attribute company promises as company claims.
6. Output ONLY one JSON object matching the schema below. No prose, no markdown fence.

SCHEMA:
{{SCHEMA}}
```

Fill `{{TOPIC}}`, `{{CLAIMS}}` (the `facts[].claim` lines of the current pack) and `{{SCHEMA}}` (`prompts/qwen_factpack.schema.json`).
Save the answer as `<project>/factpack.json`, set `"verification"` to `"qwen-first-hand"`, then run
`python3 tools/avatar-explainer/make.py <project> --stage check`. Spot-check two quotes yourself: a model's quote is not proof.
