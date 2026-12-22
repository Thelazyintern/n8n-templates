# 04 — Error alert

> Stops your automations from failing in silence. The moment any workflow breaks, you get a message with what broke and a link to fix it.

📺 Video: *7 Automation Mistakes That Quietly Cost You Money* (mistake #4)
⏱ Setup time: ~5 minutes
🔌 Accounts needed: Telegram (or Gmail)

## What it does

1. Any workflow you watch throws an error.
2. n8n starts this workflow automatically (Error Trigger).
3. You get a Telegram message with the workflow name, the step that failed, the error and a direct link to the execution.

## Setup

1. Import `workflow.json` (see the main README) and save it.
2. **Alert me on Telegram** → connect your Telegram bot and paste your chat ID (message `@userinfobot` on Telegram to get it).
   Prefer email? Delete the Telegram node, enable **Or alert me by email**, put your address and connect Gmail.
3. Open every workflow you want to watch → **⋯ → Settings → Error Workflow** → pick *Error alert — The Lazy Intern* → Save.
4. Test it: add a node that fails on purpose to a test workflow, activate it, and wait for the alert.

## Customize it

- Send the alert to a Slack or Discord channel instead of Telegram.
- Add an IF node to only alert you for your client-facing workflows.

## Troubleshooting

| Problem | Fix |
|---|---|
| No alert when a workflow fails | The Error Workflow is only used for **active** workflows running on their own, not for manual test runs. |
| "Chat not found" | Send any message to your bot first, then check the chat ID. |
