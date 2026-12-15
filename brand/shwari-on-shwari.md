# Shwari runs Shwari's official page (dogfooding)

Shwari the agency is set up as a customer of its own platform at https://ai.tryavora.space.
Target page: `https://ai.tryavora.space/b/shwari` (checked 15 Dec 2026: it returns 404, so the slug is free).
Status: LIVE since 15 Dec 2026. The admin account (BuiltWithAI Studio) was rebranded to "Shwari Agents" at the founder's request; the old values are in `builtwithai-studio-backup.md`.
Done: business settings, four services, public page published at /b/shwari (headline "Ads that get answered.", button "Book a setup call"), leftover "test" product archived (not deleted).
Still open: the page's hero banner is still the old BuiltWithAI image; no logo, phone or contact email set; business hours still the old Monday to Friday 9am to 6pm; web chat and social channels not connected; the 8 old conversations were left untouched.

## Business profile (paste into onboarding, or tell Shwari in chat)
- Business name: Shwari
- Category: Marketing and advertising agency (ad videos and AI customer-chat agents)
- Description: We make short motion-graphic ad videos for your business, and give you Shwari: a free website page and AI agents that answer your customers on Instagram, Messenger and web chat (and WhatsApp once Meta approves), take bookings and orders and send invoices. You confirm every payment yourself.
- Agent name: Shwari
- Location and timezone: Nairobi, Kenya; Africa/Nairobi
- Currency: KES (US and UK leads are quoted USD or GBP by a person, not by the agent)
- Voice: professional and friendly

## Catalogue (the agent quotes only from this list; confirm every price before it goes live)
| Item | Type | Price | Notes |
|---|---|---|---|
| Free 15-second sample ad | service | 0 | We make one for your business before you pay anything |
| Ads that get answered | service | KES 15,000 a month | 4 ad videos a month plus Shwari and your booking page. Pay only after you approve your first full video. No contract |
| Shwari only | service | KES 5,000 a month | Free website page and AI agents, no videos |
| 20-minute setup call | booking | 0 | Book a time; we set up your Shwari together |

Prices are desk research and have not been tested with buyers. International quotes (USD 299 or GBP 229 a month) are left out of the agent's catalogue on purpose.

## Booking style
- `booking_unit`: `time_slots`, `min_units`: 1, `ask_guests`: false, `cta_label`: "Book a setup call"
- Packages are enquiries: the customer sends a message, a person replies.

## Agent rules for this tenant (from CLAIMS.md)
- Never promise results, leads or sales. Say videos are made to the client's liking, with changes before they pay.
- A person confirms every payment. WhatsApp, Instagram and Messenger need Meta's approval.
- Quote only the catalogue above. Anything else goes to a person.
- Hand over to the founder for custom quotes, refunds and complaints.

## Steps to go live
1. Founder signs up at https://ai.tryavora.space (own email and password).
2. Set up the business by talking to Shwari using the profile above.
3. Add the four catalogue items; set the booking slug to `shwari`.
4. Connect web chat first; connect Instagram or Messenger when approved.
5. Check https://ai.tryavora.space/b/shwari together, then put the link in every email signature and the flyer.
6. A new business is reviewed before its agents answer customers, so allow for that wait.
