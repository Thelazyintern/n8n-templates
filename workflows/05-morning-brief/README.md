# 05 — My morning brief

> Every morning at 8, the three news stories that matter to you, summarized by AI in plain English, on your phone.

📺 Video: *AI Automation for Total Beginners: Build Your First One in 10 Minutes*
⏱ Setup time: ~10 minutes
🔌 Accounts needed: OpenAI (or any chat model), Telegram

## What it does

1. Every day at 8 a.m., the workflow wakes up.
2. It reads the latest articles from an RSS feed (no account, no key).
3. The AI picks the three most important ones for you and writes one sentence each, with the link.
4. You get it on Telegram.

## Setup

1. Import `workflow.json` (see the main README).
2. **OpenAI Chat Model** → connect your OpenAI key (a few cents a month for this).
3. **Send to my phone** → connect your Telegram bot (create one with `@BotFather`) and paste your chat ID (ask `@userinfobot`).
4. **Workflow settings → Timezone** → your time zone, or the brief arrives in the middle of the night.
5. Click **Test workflow**, check your phone, then **Activate**.

## Customize it

- **RSS Read** → any feed: your industry, your city, your favourite blog.
- **AI summary** → change "for a freelancer" to who you are. It changes everything.
- Swap the news for your unread emails or your calendar, and you get an inbox summary or a daily plan.

## Troubleshooting

| Problem | Fix |
|---|---|
| The RSS node returns an error | Some sites block bots. Try another feed address. |
| The message has stars and hashes | Keep "no markdown, plain text only" in the prompt. |
