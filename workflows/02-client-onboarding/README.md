# 02 — Client onboarding

> One form, zero admin: folder, CRM row and welcome email in about 10 seconds.

📺 Video: *coming soon*
⏱ Setup time: ~10 minutes
🔌 Accounts needed: Google Drive, Google Sheets, Gmail, OpenAI (or any chat model), Telegram (optional)

## What it does

1. Your client fills in an n8n form: name, email, company, project type, deadline.
2. Google Drive creates a folder named "Company — Project type" inside your Clients folder.
3. A new row lands in your CRM sheet, with the folder link and the status "Onboarding".
4. AI writes a short welcome email with the next steps (folder, booking link, what to prepare).
5. Gmail sends it, and you get a Telegram ping.

## Setup

1. **CRM sheet:** create a Google Sheet, name the tab `Clients`, import `clients_template.csv` (it only holds the column names).
2. **Clients folder:** create a folder in Google Drive and copy its ID (the end of its URL, after `/folders/`).
3. **Import** `workflow.json` into n8n (copy the raw file, paste on an empty canvas).
4. **Settings** node → your name, your booking link (Cal.com, Calendly…), the Clients folder ID.
5. Connect Google Drive, Google Sheets (paste your CRM sheet URL), OpenAI and Gmail.
6. **Notify me** → your Telegram chat ID (ask `@userinfobot`), or delete the node.
7. Click **Test workflow**, open the form, submit it with your own email. Then **Activate** and use the **Production URL** of the form.

## Customize it

- Add fields to the form (budget, website, phone) and map them in *Add to CRM*.
- Prefer to check the email first? In *Send welcome email*, switch to *Draft → Create*.
- Put the form link in your proposal email or on your website.

## Troubleshooting

| Problem | Fix |
|---|---|
| Folder created in the wrong place | Check `clientsFolderId` in *Settings*: only the ID, not the full URL. |
| CRM columns empty | The tab must be named `Clients` and keep the column names of the template. |
| Form link doesn't work for clients | Use the Production URL, and make sure the workflow is active. |
