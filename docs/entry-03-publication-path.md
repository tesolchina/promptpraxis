# Entry 03 publication path — ProComm WordPress wrapper + static embed

Investigated 14 Dec 2026 against the live site. This memo records how the
Entry 03 page is assembled, which layer owns each kind of edit, and what is
blocked on this VM before anything can be published.

## Targets

| Item | Value |
|---|---|
| Live entry | https://procomm.ieee.org/ai-resources/prompt-and-praxis/entry03/ |
| WordPress wrapper page | id **14120**, slug `entry03`, status `publish`, no password |
| Series landing | page **14006** `/ai-resources/prompt-and-praxis/` |
| Siblings | entry01 **14098**, entry02 **14094** |
| REST base | `https://procomm.ieee.org/wp-json/wp/v2/` |
| Static embed (live) | `https://workshops.aitutor.ink/blog-ieee/03-embed.html?v=2` |
| Source draft repo | https://github.com/tesolchina/promptpraxis (`entries/entry-03/`) |
| Static mirror repo | https://github.com/tesolchina/procomm-microlearning (private), `blog-site/ieee/` |

## Two-layer architecture (verified against live)

**Layer 1 — WordPress wrapper (page 14120).** The rendered body is only
four inline `<style>` blocks that hide the theme header/footer/nav on this
page, a frame CSS rule, and a single iframe. The wrapper carries no script
and no resize listener; the iframe height is fixed by CSS.

```
.pp-embed-frame{width:100%;border:0;display:block;height:75vh;min-height:640px;background:#fff}

<iframe class="pp-embed-frame" id="pp-entry-frame"
  src="https://workshops.aitutor.ink/blog-ieee/03-embed.html?v=2"
  title="Entry 3" loading="lazy">
```

Entry 02's wrapper is the same pattern (fixed frame, no parent resize
listener, iframe pointing at `02-embed.html`).

**Layer 2 — static embed.** Served by nginx 1.24.0 on Aliyun ECS
`i-7xv0wk4kg9cuan9m8is6` (8.163.64.139, cn-guangzhou), `Cache-Control:
no-cache, must-revalidate`. The `procomm-microlearning` mirror was verified
byte-identical to the live host for both `02-embed.html` and `03-embed.html`
(MD5 match on 14 Dec). Per the corgent deploy notes, the box docroot is
`/opt/corgent/dist/public`; a `vite build` empties `dist/public`, so anything
uploaded by hand must also be committed to the source repo or it disappears
on the next rebuild.

## Edit matrix

| Change | Layer | Where it changes |
|---|---|---|
| Page title, iframe `src`, frame height/CSS, page visibility | WP 14120 | wp-admin GUI or REST |
| Body text, figures, layout, password gate | Static embed | `blog-site/ieee/03-embed.html` + assets, then deploy to box |

## WordPress write access (no scripted login)

Skill: `ieee-procomm-wordpress-api` in `tesolchina/vibecodingskills`.

- Application Passwords are disabled (Wordfence), XML-RPC is disabled, and
  WP Engine's WAF blocks non-browser login POSTs. **Do not attempt a
  scripted login POST, and do not retry a failed one** — Wordfence can lock
  the IP out.
- Auth = browser session cookie + REST nonce, handed off from Simon's
  logged-in browser:
  - Cookie: HttpOnly `wordpress_logged_in_<md5(site url)>`, value copied
    from DevTools → Application → Cookies (invisible to `document.cookie`).
  - Nonce: from the wp-admin browser console, `wpApiSettings.nonce`.
    Expires ~12–24 h; cookie lasts ~14 d or until logout.
- Requests need a browser-like User-Agent and
  `Referer: https://procomm.ieee.org/wp-admin/`; some endpoints 403 without
  the referer.
- Helper script: `sg/scripts/wp_procomm.py` (`list-pages` / `get` / `draft`
  / `update` / `publish` / `trash`). Credentials live in the Mac-local,
  git-ignored `~/Documents/simongtd/docs/IEEEWordpress/credentials.md` —
  **this VM does not have that file**, and read-only REST is public while
  writes return 401 without the session.

## Static deploy route

1. Edit the mirror source: `procomm-microlearning` → `blog-site/ieee/`.
2. Upload to the box immediately (Mac only; VM has neither the `workbench`
   CLI nor authorized SSH):
   ```
   ~/bin/workbench upload <local-file> \
     /opt/corgent/dist/public/blog-ieee/<file> \
     -i i-7xv0wk4kg9cuan9m8is6 -r cn-guangzhou -f
   ```
3. Commit the mirror to the source repo so the next rebuild keeps the file.
4. Embed-variant convention (from entry 02): `02.html` is the standalone
   page; `02-embed.html` is identical plus the pp-height resize block before
   `</body>` — it posts `{type:'pp-height', height}` to the parent, listens
   for `pp-need-height`, and reports on load, 800 ms, 2.5 s, resize, and on
   a 1.5 s interval for 15 s.

## Live state vs local v4

**Live `03-embed.html`** is still the old outline draft:
- `<title>Entry 3 — Outline · Prompt & Praxis</title>`
- Client-side SHA-256 gate (`#e3gate`, `e3unlock()`, hash constant,
  `sessionStorage('pp-e3')`); body hidden until the gate passes.
- No pp-height resize block.

**Local v4** (not yet built to embed):
- `entries/entry-03/draft-en.md` — 1,833 words, 11 sections aligned to the
  live 12-slide deck; Claude fact/tone review in `.v2/review-v4.json`.
- Preview `entries/entry-03/03.html` with Figures 1–3.

## Embed build checklist (before publish)

1. Start from v4 `03.html`. Strip the IEEE site header block
   (`#logo-search` / `#logo` / `#search`, `procomm-logo.png`,
   `logo-ieee.svg`, main nav) and the `.ieeefooter` block — entry 02's
   embed has neither; the WP wrapper already hides theme chrome.
2. Add the 02-style pp-height resize script before `</body>`.
3. Ship assets: copy `assets/skill-map.svg`, `assets/intro-map.svg`,
   `assets/combined.svg` into the mirror `blog-site/ieee/assets/`. Fonts
   already exist in the mirror `fonts/`. The portrait JPGs are unused in the
   v4 body and do not need to ship.
4. Gate decision pending: remove the `#e3gate` block, gate script and hash
   constant for a public publish; keep them only if a gated preview is still
   required.
5. Cache-bust: after the embed changes, bump the wrapper iframe
   `?v=2` → `?v=3` (WP edit on page 14120).
6. Render-check inside an iframe at ProComm width: figures scroll
   horizontally on narrow screens; code blocks keep the nowrap override;
   captions and author bio render as expected.

## Blockers on this VM

- No WP editor session, no credentials file, no application password; WP
  writes cannot be applied from here.
- No `workbench` CLI; SSH to the box is publickey-denied for every inspected
  user, and the VM key is not authorized.

To unblock: (a) paste the cookie value + nonce into the Mac credentials file
(or authorize this session), and (b) run the box upload from the Mac, or
provide VM access to the box.

## Still pending before publish

- Two review passes: claims/numbers against evidence, then tone/de-AI.
- Pre-publish gate check.
- Metadata still unverified: Jiang & Hyland (2026), JEAP 80:101647; Dong
  et al. (2026), Linguistics and Education. Do not add a DOI from memory.

## Links

- Wrapper page REST: https://procomm.ieee.org/wp-json/wp/v2/pages/14120
- Wrapper live: https://procomm.ieee.org/ai-resources/prompt-and-praxis/entry03/
- Mirror repo: https://github.com/tesolchina/procomm-microlearning
- Source draft: https://github.com/tesolchina/promptpraxis/tree/main/entries/entry-03
- Tracking issue: https://github.com/tesolchina/promptpraxis/issues/31
