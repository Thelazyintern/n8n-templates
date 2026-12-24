# 07 — AI client assistant

> A chat page you can share with clients. An AI agent answers from a Google Sheet you control, says "I don't know" instead of inventing, and pings you on Telegram when someone wants a call.

📺 Video: *I Built an AI Assistant That Answers My Clients 24/7*
⏱ Setup time: ~15 minutes
🔌 Accounts needed: OpenAI (or any chat model), Google Sheets, Telegram

## What it does

1. A client opens your chat page and asks a question, day or night.
2. The agent reads your FAQ sheet and answers with your real prices, delays and availability.
3. If the answer isn't in the sheet, it says it doesn't know and offers to pass the question on.
4. If the person wants a call or a quote, you get a Telegram message with their name, email and what they need.

## Setup

1. Create a Google Sheet with a tab named `FAQ` and two columns in row 1: `Question`, `Answer`. Ten rows is plenty: what you do, prices, delays, availability, how to start.
2. Import `workflow.json` (see the main README).
3. **Client assistant** → in the system message, replace "freelance services" with what you sell. Keep the "never invent" line.
4. **Brain** → connect your OpenAI key.
5. **FAQ sheet** → connect Google Sheets and paste the URL of your sheet.
6. **Alert me on Telegram** → connect your Telegram bot and paste your chat ID (ask `@userinfobot`).
7. **Publish** the workflow, open **Client chat** and copy the Chat URL. Put it in your email signature, your bio or your website.

## Customize it

- Change the title, subtitle and welcome message in **Client chat** to match your brand.
- Swap Telegram for Gmail or Slack: keep the same tool description.
- Add a second sheet tab (portfolio, testimonials) as another tool, with its own description.

## Troubleshooting

| Problem | Fix |
|---|---|
| It invents a price | Check that "Only use the information from the sheet" and "never invent" are still in the system message, and keep the temperature low (0.2). |
| It answers the first question but not the follow-ups | Keep "Always call the FAQ sheet tool before every answer, including follow-up questions." |
| No Telegram message | The person must give a name and an email; check your chat ID and that the workflow is published. |
| It uses a lot of executions | On n8n Cloud, every chat message is one execution. Check your plan, or self-host. |
