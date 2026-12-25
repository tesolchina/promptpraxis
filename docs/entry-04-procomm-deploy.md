# Entry 04 — ProComm deploy handoff (prepared 25 Dec 2026)

Status: **local skeleton ready; NOT published.** The VM cannot write WordPress or
upload to the ECS static host, so the live steps below must run from the Mac / a
logged-in browser.

## Targets (mirroring Entry 03)

| Item | Value |
|---|---|
| Series landing (WP parent) | page **14006** `/ai-resources/prompt-and-praxis/` |
| Siblings | entry01 **14098** · entry02 **14094** · entry03 **14120** |
| New wrapper page slug | `entry04` → `/ai-resources/prompt-and-praxis/entry04/` |
| Static embed (ECS) | `https://workshops.aitutor.ink/blog-ieee/04-embed.html?v=1` |
| Mirror repo | `tesolchina/procomm-microlearning` → `blog-site/ieee/04-embed.html` |
| Source draft repo | `tesolchina/promptpraxis` → `entries/entry-04/` |

## What is already prepared locally

- `04-embed.html` in the mirror repo:
  - Embedded series TOC listing Entry 1–4 (Entry 4 marked "reading now").
  - Password gate (SHA-256 + `sessionStorage('pp-e4')`), body hidden until unlocked.
  - Three-module placeholder framework (Choose the idea · Run the experiments · Write and review the paper), each marked "Placeholder — to be drafted".
  - Height reporting to the WP parent via `pp-height` postMessage.
  - Draft disclaimer: model/reviewer scores are advisory, hint effect and completion rate are explicit assumptions.

## Decisions taken by default (revisable before publish)

1. **Password:** the gate currently reuses the Entry 3 preview password (same
   SHA-256 digest, constant `HASH` in the embed script). To set a separate
   Entry 4 password, compute its SHA-256 and replace that one constant; the
   plaintext must never be committed.
2. **Body:** minimal three-module placeholder only; the v7 outline draft was
   not copied over.
3. **Title:** `Running an AI Scientist pipeline once: a human-in-the-loop walkthrough`.
4. **New page stays `draft`** until Simon explicitly approves publishing.

## WP wrapper page — content to paste

Create a new page under parent 14006, slug `entry04`, status `draft`. Paste the
following as the page body (this is the same two-layer pattern as Entry 03):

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

REST equivalent (needs browser cookie + nonce; see skill `ieee-procomm-wordpress-api`):

```
POST /wp-json/wp/v2/pages
{ "title": "Entry 4: Running an AI Scientist pipeline once",
  "slug": "entry04", "parent": 14006, "status": "draft",
  "content": "<the HTML above>" }
```

## Static deploy route (Mac only — VM has no workbench CLI / SSH)

1. Confirm `04-embed.html` and `assets/banner-b2.png` are in the mirror repo.
2. Upload to the box (same route as Entry 03):
   ```
   ~/bin/workbench upload 04-embed.html /var/www/blog.ieee/ieee/ \
     -i i-7xv0wk4kg9cuan9m8is6 -r cn-guangzhou -f
   ```
   (Confirm the current docroot against the live 03 embed before uploading.)
3. Verify: `curl -s https://workshops.aitutor.ink/blog-ieee/04-embed.html?v=1` returns the gate, MD5 matches local.
4. Commit the mirror repo so the next rebuild keeps the file.

## TOC consistency

- The new embed's own TOC already lists Entry 1–4.
- If the series landing page 14006 (or the Entry 01/02/03 embeds) carries a
  separate entry list, add an Entry 4 link there pointing to
  `/ai-resources/prompt-and-praxis/entry04/`. Check each live page before editing.

## Blockers on this VM

- No procomm browser cookie / REST nonce; WP writes return 401 or a WAF block page.
- No `workbench` CLI; SSH publickey denied for the box.
- Cloudflare challenges challenge the VM IP on public REST after a call or two.

## Not done (pending Simon's explicit go)

- No page created, no publish, no contact with any venue.
- No figures, internal draft, or advisory review copied into the public embed yet.
