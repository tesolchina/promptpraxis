#!/usr/bin/env python3
import json, os, urllib.request, sys

KEY = open('/home/user/.config/cheaperinference/key').read().strip()
BASE = 'https://api.cheaperinference.com/v1'
PACKET = open('/home/user/Doubao/chats/38456041501149186/pp/entries/entry-03/.v2/packet.md').read()

SYS = ("You are a co-writer for an IEEE ProComm practitioner blog series. Follow the packet exactly. "
       "Return only the requested DRAFT / HEADINGS / UNANCHORED sections, in English.")

body = {
    "model": "claude-sonnet-5.5",
    "messages": [
        {"role": "system", "content": SYS},
        {"role": "user", "content": PACKET},
    ],
    "max_tokens": 5000,
    "temperature": 0.7,
}

req = urllib.request.Request(
    BASE + '/chat/completions',
    data=json.dumps(body).encode(),
    headers={"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"},
    method='POST',
)
# bypass proxy
opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
try:
    with opener.open(req, timeout=180) as r:
        d = json.load(r)
except Exception as e:
    print("ERROR", e, file=sys.stderr)
    sys.exit(1)

content = d['choices'][0]['message']['content']
out = '/home/user/Doubao/chats/38456041501149186/pp/entries/entry-03/.v2/draft-v2.md'
open(out, 'w').write(content)
print("model:", d.get('model'))
print("usage:", d.get('usage'))
print("saved:", out, "chars:", len(content))
