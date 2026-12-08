---
name: netlify-deploy
description: How to configure, build and deploy the React/Vite app on Netlify - netlify.toml, SPA redirect, security headers for deckofcardsapi.com, deploy previews, CLI deploys and optional Functions proxy. Use for anything about hosting or deployment.
---

# Netlify deployment

Netlify is the **only** hosting platform for this project.

## `netlify.toml` starting point
```toml
[build]
  command = "npm run build"
  publish = "dist"

[build.environment]
  NODE_VERSION = "22"

[[redirects]]            # SPA fallback (only needed if client-side routing is used)
  from = "/*"
  to = "/index.html"
  status = 200

[[headers]]
  for = "/*"
  [headers.values]
    Content-Security-Policy = "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data: https://deckofcardsapi.com; connect-src 'self' https://deckofcardsapi.com; font-src 'self' data:; frame-ancestors 'none'; base-uri 'self'"
    X-Content-Type-Options = "nosniff"
    Referrer-Policy = "strict-origin-when-cross-origin"
    Permissions-Policy = "camera=(), microphone=(), geolocation=()"

[[headers]]
  for = "/assets/*"
  [headers.values]
    Cache-Control = "public, max-age=31536000, immutable"
```
Test the CSP in a deploy preview: some animated/WebGL components need extra allowances — add the smallest one
needed and record why in `docs/deploy/deploy.md`.

## Deploy workflow
1. **Git-based (preferred):** connect the GitHub repo in Netlify → builds on push to `main`; deploy previews for pull requests.
2. **CLI (manual):** `npx netlify-cli login`, `npx netlify-cli link`, then
   `npx netlify-cli deploy --build` (draft URL) and `npx netlify-cli deploy --build --prod` (production).
3. Production deploys need the user's go-ahead (relayed by the orchestrator).

## Optional: Netlify Function proxy
Only if direct browser calls to the API become a problem (rate limits, CSP, caching). Put it in
`netlify/functions/deck.ts`, expose it at `/api/deck/*` with a redirect, cache `new/shuffle` responses briefly, and
switch `ApiCardSource` to the relative URL. Not needed for the PoC by default.

## Checklist before production
- `npm run build` passes locally; preview URL tested by QA.
- Card images and API calls work under the CSP (check the browser console).
- HTTPS on; custom domain (if any) configured; no secrets in the repo (the API needs none).

Note: cloud sessions may block Netlify hosts on the network; if `netlify-cli` can't connect, report it and use the
Git-based deploy instead.
