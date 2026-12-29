# Agent research onboarding pack

A reusable, tool-agnostic brief for getting a student research group onto an AI
agent at the start of a public-policy / evidence-based writing project. Desensitized:
no rosters, private documents, internal course links or credentials.

Companion to the GCAP 3056 course materials; published here because colleagues asked
to reuse the onboarding pattern.

## When to use it

- A group has a real public-policy topic but no AI workflow yet.
- Students know ordinary chatbots but have not used an agent that keeps context,
  plans steps and works with their files.
- You need a short first-week setup that ends with a verifiable research output,
  not a polished draft.

## Agent vs. one-shot chatbot

A chatbot answers one message and stops. An **agent** keeps the project's context,
breaks a task into steps, follows up, and can read or draft the files you give it.
Treat AI as a **reasoning engine, not an information engine**: its output is only as
good as the material and the brief you feed it. Every fact it produces still has to
be checked against a real source.

## Tool options

Any one of these works; the workflow below is the same. Pick what runs on the
students' devices.

| Tool | Maker | Entry point | Best for |
|---|---|---|---|
| Doubao | ByteDance | doubao.com/chat; desktop doubao.com/download/desktop; mobile app store search "Doubao" | Quick research, brainstorming, drafting; strong in Chinese and English |
| WorkBuddy | Tencent | workbuddy.ai (CN mirror workbuddy.cn); free tier | Ongoing team research; keeps context, works with documents; Ask → Plan → Craft flow |
| Codex | OpenAI | Sign in with a ChatGPT account; desktop Codex mode, CLI, IDE extension or web | Building small pages or tools in a project folder. ChatGPT access may be restricted in some regions |

## Common setup steps

1. **Sign in** — open the web or desktop client; the free tier is usually enough for a first week.
2. **Give it your material** — the topic, team notes, and public pages collected. Do not paste classmates' personal details, passwords or private documents.
3. **Write a plain-language brief** — role, task, context, constraints, output format. Use the template in `starter-prompt.md`.
4. **Review its plan** — step through what it proposes before it drafts; correct the course early.
5. **Verify every claim** — trace each fact to its source before reusing any output; mark anything unsourced.

## First research task

For the chosen topic, ask the agent to:

- List the main public bodies and departments that deal with this issue.
- Summarise what information is already published on their public pages.
- Flag gaps where the public material is thin.

Keep the prompt you used and the searches you ran, plus one line on what the agent
got wrong or what had to be verified. This record is evidence for later reflection.

## Checklist before reusing an AI draft

- Every number, name and link traces to a real source that was opened.
- No invented statistics, URLs, people or citations.
- Anything the agent did not know is marked as unknown, not filled in.
- The wording still sounds like the author; machine-written sentences are removed.
- AI use is disclosed where the course or publication requires it.

## Privacy

Do not paste student rosters, personal contact details, passwords or private
documents into the agent. Check what the tool does with input before uploading
anything sensitive.
