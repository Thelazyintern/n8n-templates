# 01 — Invoice autopilot

> Chases late payers every weekday morning, so you never write "just following up" again.

📺 Video: *coming soon*
⏱ Setup time: ~10 minutes
🔌 Accounts needed: Google Sheets, Gmail, OpenAI (or any chat model), Telegram (optional)

## What it does

1. Every weekday at 9am, reads your **Invoices** sheet.
2. Keeps invoices that are **Unpaid**, past their due date, and not reminded in the last 7 days.
3. Picks a tone: **friendly** (up to 7 days late), **firm** (up to 21), **final notice** (after that).
4. AI writes a short reminder with the invoice number, amount and due date.
5. Gmail sends it, and the sheet logs the reminder (counter + date).
6. You get one Telegram summary: reminders sent + total still overdue.

## Setup

1. **Copy the sheet:** create a Google Sheet, name the tab `Invoices`, and import `invoices_template.csv` (File → Import → Replace current sheet).
   Dates must stay in `YYYY-MM-DD` format (Format → Number → Plain text is the safest).
2. **Import** `workflow.json` into n8n (copy the raw file, paste on an empty canvas).
3. **Settings** node → put your name in `senderName`.
4. **Get invoices** and **Log reminder** → connect Google, paste your sheet URL, keep tab `Invoices`.
5. **OpenAI Chat Model** → connect your OpenAI key (or swap for Claude, Mistral, Gemini…).
6. **Send reminder** → connect Gmail. Test with your own email addresses first.
7. **Morning summary** → connect your Telegram bot and put your chat ID (ask `@userinfobot`). No Telegram? Delete the node.
8. Click **Test workflow**, check the emails, then **Activate**.

## Customize it

- **Prefer to review first?** In *Send reminder*, switch to *Draft → Create*. You check, you click send.
- **Different rhythm?** Change `MIN_DAYS_BETWEEN_REMINDERS` in *Compute tone* (default 7).
- **Other currency?** Change `currency: 'USD'` in *Build summary*.
- **Add your payment link** to the prompt in *Write reminder* ("Include this payment link: …").

## Troubleshooting

| Problem | Fix |
|---|---|
| Nothing happens | No invoice is both unpaid and overdue, or all were reminded in the last 7 days. That's working as intended. |
| An overdue invoice is ignored | Its `Due date` isn't `YYYY-MM-DD`. Fix the format in the sheet. |
| Sheet not updated | The `Invoice` column is used to find the row: each invoice number must be unique. |
| No Telegram message | The summary only runs when at least one reminder was sent. |
