#!/usr/bin/env python3
"""Generate Slides API batchUpdate requests to rebuild Entry 03 deck in place.

Content sourced from the Feishu drafting home + verified links.
Pending items are kept as muted TODO lines on the slide (speaker-note
writing is not exposed by the available connector).
"""
import json

INK = {"red": 0.104, "green": 0.104, "blue": 0.104}
BODY = {"red": 0.20, "green": 0.20, "blue": 0.20}
SOFT = {"red": 0.357, "green": 0.357, "blue": 0.357}
TODO = {"red": 0.54, "green": 0.54, "blue": 0.54}
ACCENT = {"red": 0.0, "green": 0.384, "blue": 0.608}

EMU = "EMU"
PAGE_W = 9144000
MARGIN = 635000
CONTENT_W = PAGE_W - 2 * MARGIN

# slide id, old shape ids, title, blocks
# block: (kind, segments); segments: (text, url|None)
# kind: bullet | plain | todo | sub | byline | linkline
SLIDES = [
    {
        "slide": "slide_74009d67",
        "old": ["title_9c885a1f", "subtitle_b1a4ee51"],
        "layout": "title",
        "title": "Reading Research Articles with Agentic AI",
        "blocks": [
            ("sub", [("Turning a paper into a structure you can see · Entry 3 · Prompt & Praxis", None)]),
            ("byline", [("Simon Wang · Andy Zheng · Winnie Fu", None)]),
            ("linkline", [("Entry 03 page", "https://procomm.ieee.org/ai-resources/prompt-and-praxis/entry03/")]),
            ("todo", [("TODO: add author profile pictures", None)]),
        ],
    },
    {
        "slide": "slide_b117b77f",
        "old": ["title_459d3521", "body_334081f0"],
        "title": "The gap: advice protects focus, but does not teach reading",
        "blocks": [
            ("bullet", [
                ("The column says “actually read”, but never shows how — ", None),
                ("Gosztyla, Nature Careers, 2022", "https://www.nature.com/articles/d41586-022-01878-7"),
            ]),
            ("bullet", [("Five habits, all defending the time around reading: put reading in the schedule · fix a sequence (skim, close read, highlight, quick summary) · block out time or clear the queue · cut distractions (PDF reader, Wi-Fi off, phone away) · make it pleasant", None)]),
            ("bullet", [("Written before the LLM era: an LLM can now simulate understanding and produce humanlike text", None)]),
            ("bullet", [("This entry picks up: what can agentic AI actually do to help us read?", None)]),
        ],
    },
    {
        "slide": "slide_866d3e2c",
        "old": ["title_83ea8392", "body_e44c6de4"],
        "title": "Key insights: teach AI how to read; AI can scale up",
        "blocks": [
            ("bullet", [("Sending an article to an LLM for a summary or another deliverable is not human-in-the-loop", None)]),
            ("bullet", [("The human reads one article; the AI learns the route and applies the skill to more articles", None)]),
        ],
    },
    {
        "slide": "slide_4a2aa09b",
        "old": ["title_45404aad", "body_7eb4e009"],
        "title": "How to teach AI",
        "blocks": [
            ("bullet", [
                ("We video-record the process of reading and commenting on a paper — ", None),
                ("Jwa, JSLW 75 (2027) 101387", "https://doi.org/10.1016/j.jslw.2026.101387"),
            ]),
            ("bullet", [("Prepare a page showing the paper’s text annotated in both languages: original voice in Chinese, translation in English", None)]),
            ("bullet", [("Then we ask the agent to visualize the analyses", None)]),
            ("plain", [("One customised reading approach the AI can learn and scale; it is not the only way to read", None)]),
        ],
    },
    {
        "slide": "slide_abf475a9",
        "old": ["title_7cf4d53b", "body_27c8115c"],
        "title": "What a skill means in the agentic AI workflow",
        "blocks": [
            ("bullet", [("A skill is a written routine: same model, same paper; the steps, output shape, and checks are written down before the reading starts", None)]),
            ("plain", [("Contract · steps · outputs · limits", None)]),
            ("bullet", [("It produces a checkable object; it fails out loud with a refusal list; it is revised visibly when evidence breaks it", None)]),
            ("linkline", [
                ("Skill file: ", None),
                ("SKILL.md", "https://github.com/tesolchina/promptpraxis/blob/main/entries/entry-03/skill/SKILL.md"),
            ]),
        ],
    },
    {
        "slide": "slide_fd11f149",
        "old": ["title_9f79afb2", "body_d11b0533"],
        "title": "One paper, mapped and checked against the text",
        "blocks": [
            ("bullet", [
                ("Jwa, JSLW 75 (2027) 101387 · DOI only, no PDF — ", None),
                ("DOI link", "https://doi.org/10.1016/j.jslw.2026.101387"),
            ]),
            ("bullet", [("Scope: Introduction ¶1–3 and review ¶4–11, stopping at Method", None)]),
            ("bullet", [("9 of 11 paragraphs verified · 2 inferred · 0 unverified", None)]),
            ("todo", [("TODO: Simon to decide whether this slide stays; the paper is introduced earlier", None)]),
        ],
    },
    {
        "slide": "slide_21c151b3",
        "old": ["title_895e51a2", "body_f92b1d45"],
        "title": "Visualization of the human reading",
        "blocks": [
            ("linkline", [
                ("Maps from the worked reading: ", None),
                ("demo folder", "https://github.com/tesolchina/promptpraxis/tree/main/entries/entry-03/demo"),
            ]),
            ("linkline", [
                ("Combined map: ", None),
                ("combined.svg", "https://github.com/tesolchina/promptpraxis/blob/main/entries/entry-03/demo/combined.svg"),
            ]),
            ("todo", [("TODO: embed the map thumbnails once the figures are final", None)]),
        ],
    },
    {
        "slide": "slide_d544b2fb",
        "old": ["title_a1a34d10", "body_710c8877"],
        "title": "The skill of reading the paper",
        "blocks": [
            ("bullet", [("How to present the skill to AI and to human users", None)]),
            ("bullet", [("Machine-readable skill file · a clearer presentation for humans · an AI critical review of the skill", None)]),
            ("linkline", [
                ("Skill folder: ", None),
                ("skill/", "https://github.com/tesolchina/promptpraxis/tree/main/entries/entry-03/skill"),
            ]),
            ("todo", [("TODO: prepare the supporting pages and artefacts", None)]),
        ],
    },
    {
        "slide": "hea4e9dd7727bef6_0_8",
        "old": ["hea4e9dd7727bef6_0_9", "hea4e9dd7727bef6_0_10"],
        "title": "Applying the skill",
        "blocks": [
            ("bullet", [("Andy’s and Winnie’s runs are in the comparison package (arm D pushed; arm E still private)", None)]),
            ("bullet", [
                ("Candidate test paper: ", None),
                ("Jiang & Hyland (2026), JEAP 80:101647", "https://doi.org/10.1016/j.jeap.2026.101647"),
            ]),
            ("todo", [("TODO: locate Dong et al. (2026), Linguistics and Education; DOI not yet verified", None)]),
        ],
    },
    {
        "slide": "hea4e9dd7727bef6_0_3",
        "old": ["hea4e9dd7727bef6_0_4", "hea4e9dd7727bef6_0_5"],
        "title": "Results of applying the skill",
        "blocks": [
            ("plain", [("Results on the two test papers — pending the runs", None)]),
            ("bullet", [("Jiang & Hyland (2026), JEAP 80:101647", None)]),
            ("bullet", [("Dong et al. (2026), Linguistics and Education — pending verification", None)]),
        ],
    },
    {
        "slide": "hea4e9dd7727bef6_0_16",
        "old": ["hea4e9dd7727bef6_0_17", "hea4e9dd7727bef6_0_18"],
        "title": "Apply the skill to other papers — readers using an agent",
        "blocks": [
            ("bullet", [("A skill file other agents can run", None)]),
            ("bullet", [("A second paper provided as a sample", None)]),
            ("linkline", [
                ("Readers share their outcome in ", None),
                ("GitHub issue #31", "https://github.com/tesolchina/promptpraxis/issues/31"),
            ]),
        ],
    },
    {
        "slide": "hea4e9dd7727bef6_0_26",
        "old": ["hea4e9dd7727bef6_0_27", "hea4e9dd7727bef6_0_28"],
        "title": "Apply the skill to other papers — readers using a chatbot",
        "blocks": [
            ("bullet", [("A prompt file that instructs a chatbot to interact with the reader", None)]),
            ("bullet", [("A second paper provided as a sample", None)]),
            ("linkline", [
                ("Readers share their outcome in ", None),
                ("issue #31", "https://github.com/tesolchina/promptpraxis/issues/31"),
                ("; the chatbot provides the instructions", None),
            ]),
        ],
    },
]

KIND_STYLE = {
    "bullet": {"size": 15, "color": BODY, "bold": False, "italic": False},
    "plain": {"size": 15, "color": BODY, "bold": False, "italic": False},
    "todo": {"size": 12, "color": TODO, "bold": False, "italic": True},
    "sub": {"size": 17, "color": SOFT, "bold": False, "italic": True},
    "byline": {"size": 13, "color": SOFT, "bold": False, "italic": False},
    "linkline": {"size": 15, "color": BODY, "bold": False, "italic": False},
}


def emu(m):
    return {"magnitude": m, "unit": EMU}


def shape_props(page, x, y, w, h):
    return {
        "pageObjectId": page,
        "size": {"width": emu(w), "height": emu(h)},
        "transform": {"scaleX": 1, "scaleY": 1, "translateX": x, "translateY": y, "unit": EMU},
    }


def build_slide(idx, s):
    reqs = []
    page = s["slide"]
    # delete old shapes
    for old in s["old"]:
        reqs.append({"deleteObject": {"objectId": old}})

    title_id = f"title_{idx:02d}x"
    body_id = f"body_{idx:02d}x"

    if s.get("layout") == "title":
        reqs.append({
            "createShape": {
                "objectId": title_id,
                "shapeType": "TEXT_BOX",
                "elementProperties": shape_props(page, MARGIN, 1700000, CONTENT_W, 1100000),
            }
        })
        reqs.append({
            "createShape": {
                "objectId": body_id,
                "shapeType": "TEXT_BOX",
                "elementProperties": shape_props(page, MARGIN, 2900000, CONTENT_W, 1700000),
            }
        })
    else:
        reqs.append({
            "createShape": {
                "objectId": title_id,
                "shapeType": "TEXT_BOX",
                "elementProperties": shape_props(page, MARGIN, 381000, CONTENT_W, 1000000),
            }
        })
        # accent rule
        rule_id = f"rule_{idx:02d}x"
        reqs.append({
            "createShape": {
                "objectId": rule_id,
                "shapeType": "RECTANGLE",
                "elementProperties": shape_props(page, MARGIN, 1330000, 1100000, 45000),
            }
        })
        reqs.append({
            "updateShapeProperties": {
                "objectId": rule_id,
                "shapeProperties": {
                    "shapeBackgroundFill": {"solidFill": {"color": {"rgbColor": ACCENT}}},
                    "outline": {"propertyState": "NOT_RENDERED"},
                },
                "fields": "shapeBackgroundFill.solidFill.color,outline.propertyState",
            }
        })
        reqs.append({
            "createShape": {
                "objectId": body_id,
                "shapeType": "TEXT_BOX",
                "elementProperties": shape_props(page, MARGIN, 1560000, CONTENT_W, 3100000),
            }
        })

    # title text
    reqs.append({"insertText": {"objectId": title_id, "text": s["title"], "insertionIndex": 0}})
    reqs.append({
        "updateTextStyle": {
            "objectId": title_id,
            "textRange": {"type": "ALL"},
            "style": {
                "fontFamily": "Arial",
                "fontSize": {"magnitude": 24 if s.get("layout") != "title" else 32, "unit": "PT"},
                "bold": True,
                "italic": False,
                "foregroundColor": {"opaqueColor": {"rgbColor": INK}},
            },
            "fields": "fontFamily,fontSize,bold,italic,foregroundColor",
        }
    })
    reqs.append({
        "updateParagraphStyle": {
            "objectId": title_id,
            "textRange": {"type": "ALL"},
            "paragraphStyle": {"alignment": "START", "lineSpacing": 110, "spaceBelow": {"magnitude": 6, "unit": "PT"}},
            "fields": "alignment,lineSpacing,spaceBelow",
        }
    })

    # body text + links
    text_parts = []
    links = []  # (start, end, url)
    cursor = 0
    for kind, segments in s["blocks"]:
        line = "".join(t for t, _ in segments)
        if kind == "bullet":
            line = "• " + line
        line += "\n"
        offset = 0
        for seg_text, url in segments:
            seg_full = seg_text
            if url:
                start = cursor + offset + (2 if kind == "bullet" else 0)
                end = start + len(seg_text)
                links.append((start, end, url))
            offset += len(seg_text)
        text_parts.append(line)
        cursor += len(line)

    body_text = "".join(text_parts)
    reqs.append({"insertText": {"objectId": body_id, "text": body_text, "insertionIndex": 0}})

    # whole-body default style
    reqs.append({
        "updateTextStyle": {
            "objectId": body_id,
            "textRange": {"type": "ALL"},
            "style": {
                "fontFamily": "Arial",
                "fontSize": {"magnitude": 15, "unit": "PT"},
                "foregroundColor": {"opaqueColor": {"rgbColor": BODY}},
            },
            "fields": "fontFamily,fontSize,foregroundColor",
        }
    })
    reqs.append({
        "updateParagraphStyle": {
            "objectId": body_id,
            "textRange": {"type": "ALL"},
            "paragraphStyle": {"alignment": "START", "lineSpacing": 115, "spaceBelow": {"magnitude": 8, "unit": "PT"}},
            "fields": "alignment,lineSpacing,spaceBelow",
        }
    })

    # per-block style overrides + link runs
    cursor = 0
    for kind, segments in s["blocks"]:
        line = "".join(t for t, _ in segments)
        if kind == "bullet":
            line = "• " + line
        line += "\n"
        start = cursor
        end = cursor + len(line)
        st = KIND_STYLE[kind]
        reqs.append({
            "updateTextStyle": {
                "objectId": body_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
                "style": {
                    "fontFamily": "Arial",
                    "fontSize": {"magnitude": st["size"], "unit": "PT"},
                    "bold": st["bold"],
                    "italic": st["italic"],
                    "foregroundColor": {"opaqueColor": {"rgbColor": st["color"]}},
                },
                "fields": "fontFamily,fontSize,bold,italic,foregroundColor",
            }
        })
        cursor = end

    for start, end, url in links:
        reqs.append({
            "updateTextStyle": {
                "objectId": body_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
                "style": {
                    "link": {"url": url},
                    "underline": True,
                    "foregroundColor": {"opaqueColor": {"rgbColor": ACCENT}},
                },
                "fields": "link,underline,foregroundColor",
            }
        })

    return reqs


PID = "1vIccBKRWUEFgg1lkm6dmHSAsUMI06Xbzj7x2fujaAvU"


def main():
    all_reqs = []
    per_slide = []
    for i, s in enumerate(SLIDES, start=1):
        reqs = build_slide(i, s)
        per_slide.append(reqs)
        all_reqs.extend(reqs)
    out = "/home/user/Doubao/chats/38460082561987586/entry03-deck/requests.json"
    with open(out, "w") as f:
        json.dump({"requests": all_reqs}, f, ensure_ascii=False, indent=1)
    base = "/home/user/Doubao/chats/38460082561987586/entry03-deck"
    with open(f"{base}/payload-slide1.json", "w") as f:
        json.dump({"presentationId": PID, "requests": per_slide[0]}, f, ensure_ascii=False, indent=1)
    with open(f"{base}/payload-rest.json", "w") as f:
        json.dump({"presentationId": PID, "requests": [r for g in per_slide[1:] for r in g]}, f, ensure_ascii=False, indent=1)
    print(f"slides={len(SLIDES)} requests={len(all_reqs)} -> {out}")


if __name__ == "__main__":
    main()
