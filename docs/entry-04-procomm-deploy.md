# Entry 04 & 05 — ProComm deploy handoff (updated 26 Dec 2026)

Status: **local skeletons ready; NOT published.** The VM cannot write WordPress or
upload to the ECS static host, so the live steps below must run from the Mac / a
logged-in browser.

## Targets (mirroring Entry 03)

| Item | Value |
|---|---|
| Series landing (WP parent) | page **14006** `/ai-resources/prompt-and-praxis/` |
| Siblings live | entry01 **14098** · entry02 **14094** · entry03 **14120** |
| Entry 4 wrapper slug | `entry04` → `/ai-resources/prompt-and-praxis/entry04/` |
| Entry 5 wrapper slug | `entry05` → `/ai-resources/prompt-and-praxis/entry05/` |
| Static embed 04 (ECS) | `https://workshops.aitutor.ink/blog-ieee/04-embed.html?v=1` |
| Static embed 05 (ECS) | `https://workshops.aitutor.ink/blog-ieee/05-embed.html?v=1` |
| Mirror repo | `tesolchina/procomm-microlearning` → `blog-site/ieee/04-embed.html`, `05-embed.html` |
| Source draft repo | `tesolchina/promptpraxis` → `entries/entry-04/`, `entries/entry-05/` |

## What is already prepared locally (mirror repo, commit e35aaad)

- `04-embed.html`: password gate (SHA-256 + `sessionStorage('pp-e4')`), three-module
  placeholder (Choose the idea · Run the experiments · Write and review the paper),
  `pp-height` reporting to the WP parent, draft disclaimer.
- `05-embed.html`: same gate pattern, `sessionStorage('pp-e5')`, three-module
  placeholder (Where Entry 04 left off · Two reader routes · Our try-out and over to
  readers), same height reporting and limits note.
- TOC in the live-style embeds 01/02/03/04/05 now lists Entry 4 and Entry 5, both
  marked `upcoming`.

## Decisions taken by default (revisable before publish)

1. **Password:** both gates currently reuse the Entry 3 preview password (same
   SHA-256 digest, constant `HASH` in each embed script). To set a separate
   password per entry, compute its SHA-256 and replace that one constant; the
   plaintext must never be committed.
2. **Body:** minimal three-module placeholder only; the v7 outline draft (04) and
   the five-part outline (05) were not copied into the public embed.
3. **Titles:**
   - 04 — `Running an AI Scientist pipeline once: a human-in-the-loop walkthrough`.
   - 05 — working title `Your turn: reading, judging, and remixing an AI research
     pipeline` (from `entries/entry-05/outline-five-parts.md`); confirm the final
     05 title before publish. The biology case is a proposal and stays out of the
     public embed.
4. **New pages stay `draft`** until Simon explicitly approves publishing.

## Live TOC caveat (read before publishing)

- The 04/05 TOC links point at the planned slugs `entry04` / `entry05`. Until those
  wrapper pages exist, those links are dead (404) on the already-live 01/02/03
  pages. Before going live, either (a) create both draft pages first, or (b) drop
  the `<a>` around 04/05 and keep them as grey upcoming text.
- If the series landing page 14006 carries a separate entry list, add 04/05 there
  too; check each live page before editing.

## WP wrapper page — content to paste

Create each new page under parent 14006, slug `entry04` / `entry05`, status `draft`.
The wrapper is the same two-layer pattern as Entry 03: a `<style>` block, an
iframe to the ECS embed, and a height-adaptive script.

### Entry 04 wrapper body

```html
<style>
.pp-embed-frame{width:100%;border:0;display:block;height:640px;min-height:640px;background:#fff}
.entry-content,article,.entry-container,.col-lg-12{margin-bottom:0 !important;padding-bottom:0 !important}
#colophon{margin-top:0 !important}
</style>
<div id="e4body"><iframe class="pp-embed-frame" id="pp-entry-frame" src="https://workshops.aitutor.ink/blog-ieee/04-embed.html?v=1" title="Entry 4" loading="lazy"></iframe></div>
<div class="e4-holder"><script>
(function(){
  var f = document.getElementById('pp-entry-frame');
  if (!f) return;
  function setH(h){ h=parseInt(h,10); if(!h||h<200) return; f.style.height=Math.max(640,h)+'px'; }
  window.addEventListener('message', function(e){
    var d=e.data; if(!d||typeof d!=='object') return;
    if(d.type!=='pp-height') return;
    if(e.source!==f.contentWindow) return;
    setH(d.height);
  });
  function ask(){ try{f.contentWindow.postMessage({type:'pp-need-height'},'*');}catch(err){} }
  f.addEventListener('load', function(){ ask(); setTimeout(ask,600); setTimeout(ask,2000); });
  window.addEventListener('resize', ask);
  setTimeout(ask,1200);
})();
</script></div>
```

### Entry 05 wrapper body

```html
<style>
.pp-embed-frame{width:100%;border:0;display:block;height:640px;min-height:640px;background:#fff}
.entry-content,article,.entry-container,.col-lg-12{margin-bottom:0 !important;padding-bottom:0 !important}
#colophon{margin-top:0 !important}
</style>
<div id="e5body"><iframe class="pp-embed-frame" id="pp-entry-frame" src="https://workshops.aitutor.ink/blog-ieee/05-embed.html?v=1" title="Entry 5" loading="lazy"></iframe></div>
<div class="e5-holder"><script>
(function(){
  var f = document.getElementById('pp-entry-frame');
  if (!f) return;
  function setH(h){ h=parseInt(h,10); if(!h||h<200) return; f.style.height=Math.max(640,h)+'px'; }
  window.addEventListener('message', function(e){
    var d=e.data; if(!d||typeof d!=='object') return;
    if(d.type!=='pp-height') return;
    if(e.source!==f.contentWindow) return;
    setH(d.height);
  });
  function ask(){ try{f.contentWindow.postMessage({type:'pp-need-height'},'*');}catch(err){} }
  f.addEventListener('load', function(){ ask(); setTimeout(ask,600); setTimeout(ask,2000); });
  window.addEventListener('resize', ask);
  setTimeout(ask,1200);
})();
</script></div>
```

REST equivalent (needs browser cookie + nonce; see skill `ieee-procomm-wordpress-api`):

```
POST /wp-json/wp/v2/pages
{ "title": "Entry 4: Running an AI Scientist pipeline once",
  "slug": "entry04", "parent": 14006, "status": "draft",
  "content": "<the 04 wrapper HTML above>" }

POST /wp-json/wp/v2/pages
{ "title": "Entry 5: Your turn — reading, judging, and remixing an AI research pipeline",
  "slug": "entry05", "parent": 14006, "status": "draft",
  "content": "<the 05 wrapper HTML above>" }
```

## Static deploy route (Mac only — VM has no workbench CLI / SSH)

1. Confirm `04-embed.html`, `05-embed.html` and `assets/banner-b2.png` are in the mirror repo.
2. Upload each to the box (same route as Entry 03):
   ```
   ~/bin/workbench upload 04-embed.html /var/www/blog.ieee/ieee/ \
     -i i-7xv0wk4kg9cuan9m8is6 -r cn-guangzhou -f
   ~/bin/workbench upload 05-embed.html /var/www/blog.ieee/ieee/ \
     -i i-7xv0wk4kg9cuan9m8is6 -r cn-guangzhou -f
   ```
   (Confirm the current docroot against the live 03 embed before uploading.)
3. Verify: `curl -s https://workshops.aitutor.ink/blog-ieee/04-embed.html?v=1` and
   `05-embed.html?v=1` return the gate, MD5 matches local.
4. Commit the mirror repo so the next rebuild keeps the files.

## Blockers on this VM

- No procomm browser cookie / REST nonce; WP writes return 401 or a WAF block page.
- No `workbench` CLI; SSH publickey denied for the box.
- Cloudflare challenges the VM IP on public REST after a call or two.

## Not done (pending Simon's explicit go)

- No pages created, no publish, no contact with any venue.
- No figures, internal draft, or advisory review copied into either public embed yet.
- 05 final title and the biology-case framing are still pending decision.
