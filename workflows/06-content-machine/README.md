# 06 — My content machine

> Paste one article, get three LinkedIn posts in your voice, approve them from your phone, and they land in your content calendar.

📺 Video: *I Turn One Article Into a Week of LinkedIn Posts*
⏱ Setup time: ~15 minutes
🔌 Accounts needed: OpenAI (or any chat model), Telegram, Google Sheets

## What it does

1. You paste an article, a newsletter or a transcript into a simple form, and pick a tone.
2. The AI writes three posts in your voice, one lesson each.
3. Telegram sends them to your phone with **Approve** and **Decline** buttons. The workflow waits for you.
4. Approved: one row per post goes into your Google Sheet with the status "ready". Declined: nothing happens, try another tone.

## Setup

1. Create a Google Sheet with a tab named `Posts` and these columns in row 1: `Date`, `Tone`, `Post`, `Status`.
2. Import `workflow.json` (see the main README).
3. **AI posts** → replace the two example posts with two of **your** real posts. This is what makes it sound like you.
4. **OpenAI Chat Model** → connect your OpenAI key.
5. **Approve on my phone** → connect your Telegram bot and paste your chat ID (ask `@userinfobot`).
6. **Add to calendar** → connect Google Sheets and paste the URL of your sheet.
7. **Activate** the workflow, open **Content button** and bookmark its *Production URL*. That's your content button.

## Customize it

- Ask for a newsletter version too, with a second AI step on the same source.
- Ask for one version per platform (LinkedIn, X, Instagram) in the same prompt.

## Troubleshooting

| Problem | Fix |
|---|---|
| The posts invent numbers | Keep "never invent a number that isn't in the source" in the prompt. |
| Nothing happens after I tap Approve | Your n8n instance must be reachable from the internet (n8n Cloud is). |
