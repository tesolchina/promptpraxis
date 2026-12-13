#!/usr/bin/env python3
"""Convert draft-en.md to Feishu mirror XML (title block already exists)."""
import html, pathlib, re

E03 = pathlib.Path("/home/user/Doubao/chats/38456041501149186/pp/entries/entry-03")
md = (E03 / "draft-en.md").read_text(encoding="utf-8").splitlines()

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'`([^`]+)`', r'\1', t)
    t = re.sub(r'\*([^*\n]+)\*', r'<em>\1</em>', t)
    return t

out = []
for ln in md:
    s = ln.strip()
    if not s:
        continue
    if s.startswith("# "):
        continue  # existing title block
    if s.startswith("*") and s.endswith("*") and len(s) > 2:
        out.append(f"<p><em>{inline(s[1:-1])}</em></p>")
    elif s.startswith("## "):
        out.append(f"<h2>{inline(s[3:].strip())}</h2>")
    else:
        out.append(f"<p>{inline(s)}</p>")

(E03 / ".v2" / "mirror.xml").write_text("\n".join(out), encoding="utf-8")
print("blocks:", len(out))
