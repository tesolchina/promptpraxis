# WP wrapper pages for Entry 04 / 05 — blocked on Cloudflare challenge (26 Dec 2026)

## Goal

Add Entry 04 and Entry 05 to the series and create two password-protected WP
pages on `procomm.ieee.org`, via the WP REST API (no headless-browser editing).

## Verified facts (read-only, anonymous REST + local repo)

- REST base: `https://procomm.ieee.org/wp-json/wp/v2/`
- Series parent page: **14006** (`prompt-and-praxis`), a landing gate that
  redirects to entry02; it does not hold a static child-link list. The TOC lives
  inside each static embed.
- Existing children (parent 14006, all `publish`, `protected:false`):
  - 14098 entry01 · 14094 entry02 · 14120 entry03
- Entry 03 live wrapper (14120) pattern: inline CSS hides the theme chrome; one
  `<iframe class="pp-embed-frame" id="pp-entry-frame" src="…/03-embed.html?v=3">`;
  a postMessage height-adaptation script listens for `{type:'pp-height'}` and
  asks for `{type:'pp-need-height'}`. The password gate is **inside the static
  embed** (frontend SHA-256 gate), not a WP native `post_password`.
- Local embeds ready: `mirror-pl/blog-site/ieee/04-embed.html`, `05-embed.html`.
  Each already has its own frontend gate (`e4gate/e5gate`, `e4body/e5body`),
  HASH digest reusing the Entry 3 preview password, five-entry TOC with all
  entry04/entry05 links, and its own height-reporting postMessage.
- The static embeds 04/05 are **not deployed** yet:
  `https://workshops.aitutor.ink/blog-ieee/04-embed.html` and `05-embed.html`
  currently return 404. A WP wrapper would load a 404 iframe until the static
  embed is deployed.

## Blocker

All VM egress to the REST API is challenged by Cloudflare:

- `urllib`/`curl` with cookie + nonce + browser UA + wp-admin Referer → 403
  `cf-mitigated: challenge` ("Just a moment…").
- Playwright headless Chromium → 403 challenge page.
- The managed BU browser lands on the "正在进行安全验证" Turnstile page and
  does not clear it automatically.
- The server-side reader (`web_fetch`) can pass CF and read anonymous REST JSON,
  but it cannot issue a POST write.

This is an environment-level risk control (VM egress IP + automation fingerprint),
not a credential failure. Per the skill, do **not** retry a scripted login POST
(Wordfence lockout risk); refresh cookie/nonce from the Feishu credentials doc
only when calls return 403 / a non-JSON block page.

## Prepared, not applied

A draft-only create script is ready and passes dry-run (two payloads built,
1224 bytes wrapper each): parent 14006, slugs `entry04`/`entry05`, status
`draft`, wrapper mirroring 14120 (iframe + postMessage height script). Default
`draft` because the skill rule is: publish only on Simon's explicit go.

## Decisions pending Simon (not acted on)

1. **Status**: create as `draft` now, or `publish` alongside the frontend gate?
   (Static embed 404 until deployed, so a published wrapper would show an empty
   iframe behind the gate.)
2. **Password protection**: keep the existing series pattern — frontend SHA-256
   gate inside the embed — or use a WP native `post_password`?
3. **Password**: do 04/05 keep the Entry 3 preview password digest, or get a
   separate new password (plaintext needed to recompute the SHA-256 HASH)?
4. TOC on the WP parent/menu: the embed TOC already lists 04/05; confirm whether
   any WP nav menu also needs the two links.

## Recovery path

Once the CF challenge clears for this egress (or a clean browser session supplies
fresh cookie + nonce / cf_clearance): run the create script with `--apply`, then
read back with `context=edit` to verify slug/parent/status/iframe; deploy the
04/05 static embeds before any publish.
