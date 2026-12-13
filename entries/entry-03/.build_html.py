#!/usr/bin/env python3
"""Generate entries/entry-03/03.html preview from draft-en.md, using entry-02 HTML scaffold."""
import html, re, pathlib

ROOT = pathlib.Path("/home/user/Doubao/chats/38456041501149186/pp/entries")
E02 = ROOT / "entry-02" / "entry-02.html"
E03 = ROOT / "entry-03"
DRAFT = E03 / "draft-en.md"
OUT = E03 / "03.html"

# --- parse draft ---
lines = DRAFT.read_text(encoding="utf-8").splitlines()
title = None
standfirst = None
sections = []  # list of (heading, [paragraphs])
cur = None
for ln in lines:
    s = ln.strip()
    if not s:
        continue
    if s.startswith("# "):
        title = s[2:].strip()
    elif s.startswith("*") and s.endswith("*") and len(s) > 2:
        standfirst = s[1:-1].strip()
    elif s.startswith("## "):
        cur = (s[3:].strip(), [])
        sections.append(cur)
    else:
        cur[1].append(s)

def esc(t):
    return html.escape(t, quote=False)

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'`([^`]+)`', r'<code style="white-space:nowrap !important;overflow-wrap:normal !important;word-break:normal !important;">\1</code>', t)
    t = re.sub(r'\*([^*\n]+)\*', r'<em>\1</em>', t)
    return t

# --- body blocks ---
body = []
fig_combined_done = False
fig_intro_done = False
for idx, (heading, paras) in enumerate(sections, start=1):
    m = re.match(r"(\d+)\.\s*(.*)", heading)
    num, htext = m.group(1), m.group(2)
    body.append(f'<h2><span class="partnum">Part {num} &middot;</span> {esc(htext)}</h2>')
    for p in paras:
        body.append(f"<p>{inline(p)}</p>")
    # Figure 1: skill routine map, end of section 4
    if num == "4":
        body.append(
            '<div class="figure-box">'
            '<img src="assets/skill-map.svg" alt="Figure 1: The intro-mapper skill as inputs, outputs, steps, refusal list and hard rules" class="figure-img">'
            '<div class="figure-caption"><span class="fig-badge">Figure 1</span>'
            '<div class="fig-content"><strong>The intro-mapper skill as a written routine.</strong> Inputs, outputs, the seven steps, the refusal list and the hard rules are fixed before the reading starts; the model does not decide the shape mid-read.</div>'
            '</div></div>'
        )
    # Figure 2: local ladder, end of section 5
    if num == "5":
        body.append(
            '<div class="figure-box">'
            '<img src="assets/intro-map.svg" alt="Figure 2: Local narrowing ladder inside ¶1–¶3" class="figure-img">'
            '<div class="figure-caption"><span class="fig-badge">Figure 2</span>'
            '<div class="fig-content"><strong>The local narrowing ladder inside ¶1–¶3.</strong> It stays confined to the opening span; the whole passage is two-pass.</div>'
            '</div></div>'
        )
    # Figure 3: combined two-pass overview, end of section 6
    if num == "6":
        body.append(
            '<div class="figure-box">'
            '<img src="assets/combined.svg" alt="Figure 3: Review map over paragraphs ¶1–¶11, two-pass shape" class="figure-img">'
            '<div class="figure-caption"><span class="fig-badge">Figure 3</span>'
            '<div class="fig-content"><strong>The review map over ¶1–¶11.</strong> The model previewed at ¶3 and re-derived at ¶11; the top-level shape is two-pass, not one vertical climb. Introduction and review only; not a whole-paper overview.</div>'
            '</div></div>'
        )

body_html = "\n\n  ".join(body)

middle = f"""<div class="wrap entryarea">

  <details class="series-toc toc-bar" open>
  <summary class="toc-title">Table of Contents</summary>
  <nav aria-label="Entries in this series">
    <ol class="toc-list">
      <li><a href="https://blog.simonsays.hk/ieee/01.html" target="_blank" rel="noopener">Entry 1 &mdash; From plain texts to playable</a> <span class="toc-now">&middot; earlier entry</span></li>
      <li><a href="https://blog.simonsays.hk/ieee/02.html" target="_blank" rel="noopener">Entry 2 &mdash; Introduction to Agentic AI: a hands-on lesson for academic literature management</a> <span class="toc-now">&middot; earlier entry</span></li>
      <li class="toc-current"><a href="03.html">Entry 3 &mdash; Reading Research Articles with Agentic AI</a> <span class="toc-now">&middot; reading now</span></li>
    </ol>
  </nav>
  <p class="toc-note">Later entries follow every two weeks.</p>
</details>

  <details class="prelude" open>
  <summary class="prelude-h">About this blog series</summary>
  <p>Dr Simon Wang is <a href="https://lc.hkbu.edu.hk/main/simonwang/">Lecturer in English and Innovation Officer</a> at the Language Centre, Hong Kong Baptist University. This series documents his experiments with AI technologies, and his exploration of how professional communication researchers, teachers and practitioners can communicate more effectively with large language models. Entries are written collaboratively: the AI model drafts the text, he directs and corrects it, and he reviews every sentence as gatekeeper before taking full responsibility for what is published. The code shared in these entries is open-sourced in the <a href="https://github.com/tesolchina/promptpraxis">series repository</a>.</p>
  <p class="prelude-fine">All assertions, experiments and outcomes in these entries are his own; they are not an endorsement by IEEE, IEEE ProComm, or IEEE as a whole.</p>
</details>

<div class="seriesband">
    <span class="entryflag">Entry 3</span>
    <div class="sbtitle">Prompt &amp; Praxis</div>
    <div class="sbsub">Experiments in AI and professional communication</div>
    <div class="sbby">A working series for IEEE ProComm &middot; Simon Wang, Hong Kong Baptist University</div>
</div>

  <div class="cols">
  <div class="colmain">

  <p class="entry-date"><time datetime="2026-12-14">Entry Three &middot; 14 December 2026</time></p>
  <h1>{esc(title)}</h1>

  <p class="subtitle">One reader, one paper, one map, made and checked with the reader watching.</p>

  <p class="standfirst">{esc(standfirst)}</p>

  {body_html}

  <h3>Footnotes</h3>
  <p id="fn1"><b>1.</b> Gosztyla, M. (2022). <i>How to find, read and organize papers</i>. Nature Careers, 07 July 2022. <a href="https://doi.org/10.1038/d41586-022-01878-7">doi:10.1038/d41586-022-01878-7</a>.</p>
  <p id="fn2"><b>2.</b> Worked paper: Jwa, S. (2027). Enhancing learner autonomy: Action research in a ChatGPT-assisted L2 writing classroom. <i>Journal of Second Language Writing</i> 75, 101387. <a href="https://doi.org/10.1016/j.jslw.2026.101387">doi:10.1016/j.jslw.2026.101387</a>. Readings are limited to the Introduction and Literature review, up to Method.</p>
  <p id="fn3"><b>3.</b> The reading routine shared here: <a href="https://github.com/tesolchina/promptpraxis/tree/main/entries/entry-03/skill"><code>entries/entry-03/skill/</code></a> in the series repository.</p>

  <div class="backlink">
    <p>&larr; <a href="https://blog.simonsays.hk/ieee/02.html">Entry 2: Introduction to Agentic AI</a> covered finding and managing the literature; this entry picks up the reading step.</p>
  </div>

    </div>
  </div>
</div>
"""

# --- splice into template ---
tpl = E02.read_text(encoding="utf-8")
tpl = re.sub(r"<title>.*?</title>", "<title>Entry 3 — Reading Research Articles with Agentic AI · Prompt &amp; Praxis</title>", tpl)
tpl = re.sub(r'<meta name="description" content="[^"]*">',
             '<meta name="description" content="Entry 3 of Prompt & Praxis: a competent prompt can find the parts; the expert supplies the relations and pays for them with anchors. One reader, one paper, one map, made and checked with the reader watching.">', tpl)
# keep tall flowchart SVGs from dominating the preview
tpl = tpl.replace("</head>", "<style>.figure-img{max-height:520px;object-fit:contain;background:#fff} body code{white-space:nowrap !important;word-break:normal !important;overflow-wrap:normal !important;}</style>\n</head>")

start = tpl.index('<div class="wrap entryarea">')
end = tpl.index('<footer class="ieeefooter">')
out = tpl[:start] + middle + "\n\n" + tpl[end:]
OUT.write_text(out, encoding="utf-8")
print("written", OUT, "bytes", len(out))
