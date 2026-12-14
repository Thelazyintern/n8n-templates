# 03 — Inbox triage

> Sorts your inbox with AI, drafts your client replies, and only pings you when it's urgent. Never sends anything.

📺 Video: *coming soon*
⏱ Setup time: ~15 minutes
🔌 Accounts needed: Gmail, OpenAI (or any chat model), Telegram (optional)

## What it does

1. Every 5 minutes, checks your Gmail inbox for new emails.
2. An AI classifier sorts each one: **Client request, Billing, Newsletter, Sales pitch, Other**.
3. Each email gets its Gmail label.
4. **Client requests:** AI writes a reply and saves it as a **draft in the thread**. If the email is urgent (deadline within 48h, something broken, angry client), you get a Telegram alert.
5. **Newsletters:** marked as read and archived (still under their label).

Nothing is ever sent without you.

## Setup

1. In Gmail, create 5 labels: `Client`, `Billing`, `Newsletter`, `Sales pitch`, `Other`.
2. **Import** `workflow.json` into n8n (copy the raw file, paste on an empty canvas).
3. Connect Gmail in every Gmail node, and OpenAI in *OpenAI Chat Model*.
4. In each **Label:** node, pick the matching label in *Label Names or IDs*.
5. **Settings** → the name that signs your drafts.
6. **Ping me** → your Telegram chat ID (ask `@userinfobot`), or delete the node.
7. Send yourself a few test emails, click **Test workflow**, check labels and drafts. Then **Activate**.

## Privacy note

Your emails are sent to the AI model you connect, so pick a provider you trust with client data. Only the first 3,000 characters of each email are used.

## Customize it

- Change the categories (and their descriptions) in *Sort email*: plain English, no rules to maintain.
- Want drafts for Billing too? Copy the *Write draft reply → Save as draft* pair onto that branch.
- Tune what "urgent" means in the *Is it urgent?* prompt.

## Troubleshooting

| Problem | Fix |
|---|---|
| Label nodes fail | A label is not selected, or doesn't exist in Gmail yet. |
| Old emails get processed | The trigger only picks up emails that arrive after activation. Archive or label old ones first. |
| Drafts in the wrong language | The prompt matches the email's language; add "Always reply in English" if you prefer. |
