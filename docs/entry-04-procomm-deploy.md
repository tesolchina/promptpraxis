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

## Static deploy route — ECS corgent box (recon 26 Dec; RunCommand channel works)

The embeds are **static files served by nginx on the corgent box**; they do NOT go
through WordPress. The WP wrapper only holds the iframe pointing here.

| Item | Value (verified on the box) |
|---|---|
| Instance | `i-7xv0wk4kg9cuan9m8is6` (`corgent`, 8.163.64.139, cn-guangzhou) |
| nginx alias | `location /blog-ieee/ { alias /var/www/blog.ieee/ieee/; }` (`/etc/nginx/conf.d/workshops.conf`) |
| Docroot | `/var/www/blog.ieee/ieee/` |
| Per-file backup dir | `/var/www/blog.ieee/backup/` (existing; back up before overwrite) |
| Access channel | Aliyun Cloud Assistant `ecs RunCommand` (root, agent) — SSH publickey still denied; `workbench` CLI absent on VM. `default` aliyun CLI AK valid in cn-guangzhou. |

Box state: `git/curl/wget` present; `/var/www/blog.ieee/ieee/` is **not** a git repo;
no GitHub credential, no ossutil on the box; private GitHub raw not anonymously reachable;
OSS endpoint `oss-cn-guangzhou.aliyuncs.com` reachable (403 anon).

Candidate file transfer (needs Simon's go before writing to the box):
1. **OSS temporary staging (preferred):** VM uploads `04-embed.html`, `05-embed.html`, and
   the updated `01/02/03-embed.html` to a temp object in an existing cn-guangzhou bucket,
   take a signed URL, then `RunCommand` backs up current files to `backup/`, `wget`s the new
   ones into the docroot, verifies MD5; delete temp objects after.
2. **base64 inline:** small files only; check `CommandContent` size limit first.
3. **Private repo clone on box:** needs a temporary GitHub token on a shared root box — not preferred.

Verify after upload:
- `curl -s https://workshops.aitutor.ink/blog-ieee/04-embed.html?v=1` and
  `05-embed.html?v=1` return the gate; MD5 matches the local mirror.
- Existing 01/02/03 TOC now lists Entry 4 and Entry 5.
- Commit the mirror repo so the next rebuild keeps the files.

## Blockers on this VM

- WP wrapper writes: no procomm browser cookie / REST nonce; WP writes return 401 or a WAF
  block page. This part still needs the logged-in browser (cookie value + nonce hand-off).
- ECS static: SSH publickey denied and no `workbench` CLI, but Cloud Assistant `RunCommand`
  works; the remaining open step is the file-transfer route (OSS staging vs base64), pending go.
- Cloudflare challenges the VM IP on public WP REST after a call or two.

## Not done (pending Simon's explicit go)

- No pages created, no publish, no contact with any venue.
- No figures, internal draft, or advisory review copied into either public embed yet.
- 05 final title and the biology-case framing are still pending decision.
