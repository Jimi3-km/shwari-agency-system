# Shwari agency outreach system

Finds businesses that already run ads, builds each one a voiced 15-second ad video, drafts a personal email in Gmail, and tracks every send and reply on a local dashboard. A person approves every send.

Offer: 4 ad videos a month plus Shwari (AI chat team and booking page) for KES 15,000 (US and UK prices in `GLOBAL.md`). Rules on what we may say are in `CLAIMS.md`.

## What is in here
| Path | What |
|---|---|
| `.claude/skills/shwari-agency-offer/` | The offer, scoring, email template, SOP and global offer |
| `.claude/agents/` | Four agents: scout, researcher, ad-maker, packager |
| `tools/client-ads/` | Remotion ad template, free neural voice-over, renderer |
| `tools/tracker/` | `track.mjs` logs events, `report.mjs` builds `outreach/dashboard.html` |
| `artifacts/` | The launch video pipeline and the A4 and phone flyer sources (rebuild with their own README; renders are not stored) |
| `.claude/skills/shwari-marketing/` | What we can say publicly, and how public images are made |
| `apps/shwaricloser/` | Source of the shared team dashboard (see `docs/SHWARICLOSER.md`) |
| `integrations/harvey/` | Optional Harvey config (not required) |
| `brand/` | Brand guide (`BRAND.md`) and the offer and prices (`brand.json`, shown on the dashboard) |
| `outreach.example/` | Empty CSV headers. Copy to `outreach/` |

## Set up (once)
1. Install Node 20+, Python 3.10+ and Claude Code.
2. `cp -r outreach.example outreach` (this folder is git-ignored: lead data never goes to GitHub).
3. `cd tools/client-ads && npm install && pip install -r requirements.txt`
4. Connect Gmail (read and draft) and Supabase in Claude Code, for example through Composio.
5. Optional: put a music bed at `tools/client-ads/assets/music.wav`. Without it ads have voice only.
6. Optional: add the roxan MCP server. Copy the line from `.mcp.json.example`, or run `claude mcp add --transport http roxan "<url with your own key>"`. The key is personal: do not commit it.
7. Before the first send, fill in your sender name, agency name, phone and a postal address (US) in `SKILL.md`.

## Daily use
- Say **"run the Shwari outreach"** in Claude Code. The agents find leads, research, render ads and create Gmail drafts. Nothing is sent until you say yes to the batch.
- After sending: `node tools/tracker/track.mjs add <slug> sent`, then `node tools/tracker/report.mjs` and open `outreach/dashboard.html`.
- Say **"check replies"** to log answers. Any "stop" or "no" marks the lead opted out.
- Render one ad by hand: `node tools/client-ads/make-ad.mjs outreach/<slug>` (about 3 minutes).

## Honest status
Videos work. Lead sourcing is the weak part: many advertisers publish no email. No campaign has been sent yet, and prices are desk research that buyers have not tested. Check Kenyan, UK and US email rules with a lawyer before sending in volume.

Remotion is free for individuals and teams of up to 3; larger companies need its paid licence.

## Brand
The brand is **Shwari**: "Ads that get answered." See `brand/BRAND.md`. To keep your lead data outside the repo, set `OUTREACH_DIR` to its folder before running the tracker scripts.

## Team
Everyone logs to one shared dashboard, shwaricloser, identified by their own Claude account. Setup and sharing steps: `docs/SHWARICLOSER.md`.

## Lead generation with no model tokens
`tools/leadgen/` finds and prepares leads by script:
1. Get candidate websites from LeadLayer (`search_companies`, Free plan works for country, industry and size) or your own list. Put them in a CSV: `domain,name,industry,city,country`.
2. `cd tools/leadgen && npm install`, then `node enrich.mjs candidates.csv`. Puppeteer visits each business's own site (robots.txt respected, one at a time) and reads the published email, Shopify products and prices, ad-pixel signals and photos. Qualifies a lead only with a published email, 3+ priced products and an ad pixel.
3. `node brief.mjs` writes `brief.json` (ad) and `email.json` (draft) per lead. Create `outreach/sender.json` with `{"name","agency","phone","postal"}` first; US emails need your real postal address and stay marked until it is set.
4. `node render-all.mjs` renders each ad (about 3 minutes each).
Set `OUTREACH_DIR` to your private outreach folder. A pixel on the site shows tracking is installed, not that an ad is live: emails must not claim they run ads.
We do not scrape Meta Ad Library or Google Maps in bulk (their terms forbid it); use their official APIs if you need that.
