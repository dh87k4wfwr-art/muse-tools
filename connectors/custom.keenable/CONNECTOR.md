# Keenable

Web search and page fetch for AI agents, on Keenable's own index.
Installed 2026-12-23 at the user's request from https://keenable.ai.
Docs: https://docs.keenable.ai

## Access

- Keyless public tier. No account or API key is stored.
- Endpoints: `POST https://api.keenable.ai/v1/search/public` and
  `POST https://api.keenable.ai/v1/fetch/public`, with an
  `X-Keenable-Title` header naming the app.
- Keyless limits apply per IP and may change. A 429 means wait for
  `Retry-After` seconds, except `public_domain_requires_api_key`,
  which needs a signed-in route and should not be retried.
- Do not send secrets or personal data in queries or fetch prompts.
  Keyless calls are logged by Keenable under its default data policy.
- Higher limits, Live Monitors and SELECT need a Keenable account or
  API key, which is not set up. Ask the user before signing up or
  adding a key. Never ask for a key in chat.

## Commands

Search:

```bash
python3 ~/workspace/custom-connectors/custom.keenable/bin/keenable.py search "query" --max-results 5
```

Fetch pages as markdown, optionally with a prompt:

```bash
python3 ~/workspace/custom-connectors/custom.keenable/bin/keenable.py fetch https://example.com
python3 ~/workspace/custom-connectors/custom.keenable/bin/keenable.py fetch https://example.com --prompt "Summarize in 2-3 sentences."
```

Fetch reads up to 10 URLs per call on the public tier. Check each
result entry: a page that cannot be read carries `error` instead of
`content`.

## Verified

- 2026-12-23: search for "Keenable web search API" returned 3 ranked
  results with titles, URLs and snippets.
- 2026-12-23: fetch of https://keenable.ai with a Chinese summary
  prompt returned a one-sentence summary.

## Related skills

- `keenable_search` at `~/workspace/custom-skills/keenable_search/SKILL.md`
