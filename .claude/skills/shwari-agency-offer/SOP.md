# SOP: Shwari outreach (leads -> research -> ad -> email)

Run when the user says "run the Shwari outreach". Invoking it authorises dispatching the four agents. It never authorises sending.

```
you: category, market (KE, US, GB), city, N (default: salons, Nairobi KE, 10)
 1 lead-scout (haiku)  -> outreach/leads.csv
 2 researcher (haiku)  -> outreach/<slug>/lead.json
 3 ad-maker   (sonnet) -> outreach/<slug>/brief.json vo.mp3 ad.mp4 ad.jpg
 4 packager   (haiku)  -> Gmail drafts
 5 approval: one "send" from the user -> orchestrator sends the drafts
```

## Orchestrator rules (token budget)
- One agent per stage for the whole batch, run in order. Not one per lead.
- Agents hand over through files and reply one line per lead. Do not read their files back unless a line reports a problem.
- A lead that fails a gate is dropped, not retried.
- Videos come from the template: an ad is about 15 lines of JSON, never new code.
- No screenshots while scouting or researching; one thumbnail look per video.
- Target batch of 10: stop and report if a stage needs more than twice the calls of the previous batch.

## Global market (US and UK)
Same stages, one batch per market, `country` in every row. Offer and legal gates: `GLOBAL.md`.

## Before the first run (once)
1. Sender address: the connected Gmail account. Confirm it is the address to pitch from; a work address belongs to the employer and cold email puts its domain at risk. Better: connect an address on your own agency domain.
2. Agency name, phone and signature.
3. A public Supabase Storage bucket `ad-samples` (with the user's yes), and its project ref.
4. Tell the user: each sample video is reachable by anyone who has its link.

## Stage 1: scout
Meta Ad Library first (count each advertiser's live ads); Google Ads Transparency Center only to check a known name. Gate: score 4+ (v2 scoring in SKILL.md), 3+ ads live now, not in the suppression list (`opted_out`, `no`, `client`, or already contacted).

## Stage 2: research
lead.json: `{business, slug, website, category, city, ad: {platform, date, offer, asks_to}, services_with_prices: [], hours, contact_handle, email, email_source, brand_colour, observation, photo_urls: []}`.
Gate: published business email and one true observation about a live ad.

## Stage 3: ad
Video engine: Remotion template in `tools/client-ads/` (approach and pacing rules from github.com/johnvictorpaul95/automatic-video-generator: something moves all the time, a new look every scene, spring pops, whoosh on cuts, word-lit captions). Voice: its Edge-TTS engine, free, no key.

brief.json:
```json
{"business":"","country":"KE|US|GB","accent":"#RRGGBB","hook":"max 7 words","points":["max 5 words","",""],"cta":"max 5 words","contact":"@handle or number","photos":[],"vo":"max 35 words"}
```
- Hook: the customer's desire or problem in their trade. Points: real offers, prices and hours from lead.json only. No discounts, reviews, rankings or urgency they did not publish.
- Photos: files in the lead folder, only the business's own published ones, without identifiable people; otherwise none.
- `vo` is spoken: write prices as words ("fifteen hundred shillings"). The voice follows `country`; set `voice` to override.
- Render: `node tools/client-ads/make-ad.mjs outreach/<slug>` (about 3 minutes; run one at a time, in the background).
- Remotion is free for individuals and teams of up to 3; a bigger company needs its paid licence.

## Stage 4: package
1. SUPABASE_CREATE_SIGNED_UPLOAD_URL for `ad-samples/<slug>-<8 random hex>.mp4`, then PUT the file with curl to the signed URL. The link is `https://<ref>.supabase.co/storage/v1/object/public/ad-samples/<name>`.
2. Draft with the SKILL.md email, with the sample line: "I made you a 15-second sample: <link>. It is yours to watch; nothing to pay." One link, no attachment (better delivery).

## Stage 5: approve and send
Show a table: business, to, subject, video path. Send only on a clear yes, only the rows approved, with GMAIL_SEND_DRAFT. Then set `sent`, `sent_date`. At most 10 first emails a day.

## Follow-up and learning
Day 4 and day 10, drafted and approved the same way; then stop. A reply of "no" sets `opted_out` the same day and the sample is deleted from storage.
After each batch add one line to `outreach/results.md`: sent, bounced, replied, positive, pilots. After 30 sends change one thing: category, hook or subject.

## Tracking (dashboard)
Every send and every answer is logged, so `outreach/dashboard.html` is always true. Tools are in `tools/tracker/`.
- After each send: `node tools/tracker/track.mjs add <slug> sent` (use `followup` for follow-ups). This also updates the lead's status in leads.csv.
- Check replies when the user says "check replies": for each lead with status `sent`, search the connected Gmail (read only) for threads from that address, summarise any reply in one line, and log it: `reply`, `positive`, `negative`, `opt_out` (any "stop", "unsubscribe" or "no" = `opt_out`, same day), `bounce`, then `call`, `pilot`, `won` or `lost` as the user reports. Put the reply gist in the note; never paste personal details beyond the business's own words.
- Then `node tools/tracker/report.mjs` and open `outreach/dashboard.html` (funnel, per-market numbers, every lead's status, feedback log).
- Learning: after 30 sends compare reply rate by market, trade, hook and subject, and change one thing.

## Team logging (shwaricloser)
When more than one person runs this SOP, the shared record is the shwaricloser artifact (`docs/SHWARICLOSER.md`, id `73d00043-f84a-4153-a650-4e1fcdf1b6f9`). It runs under the current user's Claude account.
- Once per session call `db_whoami` on that id and keep the returned `id` as `by`.
- **Before** scouting or researching a business, `db_get` `leads/<slug>`. If it exists, skip it and tell the user who owns it. Never contact a business twice.
- **New lead:** `db_write` set `leads/<slug>` = `{slug,business,city,country (KE|US|GB),category,website (https only, else ""),status:"scouted",owner:<by>,created:<ms>,updated:<ms>}`. No emails or phone numbers.
- **After every send, reply or outcome:** `db_write` set `events/<ms>-<rand>` = `{slug,type,note,by,at:<ms>}` and `update` `leads/<slug>` status (sent, replied, interested, declined, opted_out, bounced, in_talks, client, lost) with `updated`. `update` needs `ifVersion` from `db_get`.
- **Detail view fields** on `leads/<slug>`: `video` (`videos/<slug>.mp4`), `email_subject`, `email_body` (no recipient address), `drafted_at`, `sent_at`. Write them when the Gmail draft is created (status `drafted`) and when it is sent (status `sent`, plus a `sent` event).
- **Videos:** the page plays files that are part of the artifact. To add one, republish with `publish_files` in patch mode, adding `videos/<slug>.mp4` (needs Editor access, base_version from `get_artifact`). Videos must be H.264 yuv420p (make-ad.mjs does this).
- Types: sent, followup, reply, positive, negative, opt_out, bounce, call, pilot, won, lost, note.
- If a lead is `opted_out` or `bounced`, never draft or send to it.
Local `track.mjs` and `report.mjs` still work for a private, single-user view.

## Stage 6: close and onboard
A yes is not a close until the client is live on Shwari. Follow "Closing and onboarding" in SKILL.md: onboard at https://ai.tryavora.space (official address), confirm their free website page, and log `won`, then `onboard`, then `live` in shwaricloser. Follow-ups use the same offer points (free website page, AI agents that do the work).
