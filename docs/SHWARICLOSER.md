# shwaricloser: the shared team dashboard

shwaricloser is a Claude artifact (a hosted page with a shared database). Everyone on the team opens the same page. Each action is saved under the teammate's Claude account name, so the team sees who found, emailed and closed each lead, and nobody emails the same business twice.

- Page: https://claude.ai/artifact/FJTdxGPUFgyNjrRkK5mHon
- Artifact id (needed by Claude when logging): `73d00043-f84a-4153-a650-4e1fcdf1b6f9`
- Source: `apps/shwaricloser/index.html`

## One-time: the owner shares it
Only the owner can do this, in claude.ai (Claude cannot change sharing).
1. Open the page, choose **Share**.
2. Share with your organisation, or invite each teammate by email.
3. Give them **Contributor** access. Viewers and Commenters can read but cannot log anything.
4. If someone is outside your Claude organisation, invite them as a guest.

## Each teammate
1. Open the link while signed in to claude.ai. The page shows "Signed in as <your Claude name>".
2. Clone this repo and follow `README.md` (skills, agents, ad engine).
3. In Claude Code, connect the **Claude artifacts** connector so Claude can log for you. Your identity then comes from your own account.
4. Say "run the Shwari outreach". After each batch, Claude logs to shwaricloser as described in the SOP ("Team logging").

## What is tracked
- **Leads:** business, city, market, category, website, stage, owner, sample video, drafted email text, drafted and sent dates.
- **Events:** sent, follow-up, reply, interested, not interested, opted out, bounced, call, pilot, client, lost, note, each with who and when.
- **Team table:** per person leads, emails sent, follow-ups, replies, interested, clients, last active.

## Lead detail view
Click a business to open its page: stage tracker (Found to Client), the sample video player, the drafted email (subject, text, copy button, editable), a stage selector, log buttons and the full history.

## What is NOT stored
Business email addresses and phone numbers stay in Gmail and your local outreach/ folder. The page does store the drafted email text and the sample videos, and says so on screen, because anyone with access can read them.

## Limits to know
- Names shown are Claude account display names. The page stores only an opaque account id and looks up the name each time.
- The owner and editors in a Team or Enterprise organisation can see who opened the page and when.
- A teammate with Contributor access can edit or delete shared rows. Treat it as a trusted-team tool, not an audit log.
- An opted-out or bounced lead shows "Do not email" and the Sent button is locked on this page. Claude must also check status before drafting.
