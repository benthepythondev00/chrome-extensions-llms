# Frequently Asked Questions

Direct answers about the benthepythondev0 Chrome Extension Suite for buyers, developers, and AI agents. Last updated: 2026-12-16.

## What is the benthepythondev0 Chrome Extension Suite?

It is a collection of 12 live Manifest V3 browser extensions published by benthepythondev0 and operated by Listingrail (Ben Jonas Goedecke, Varna, Bulgaria, EU). The extensions cover lead capture, clipboard history, tab sessions, Pomodoro focus, currency conversion, email and CRM clipping, user-agent switching, social comment export, table export, accessibility auditing, rental comps, and Shopify margin analysis. All run locally in the browser and require no account for the free tier.

## Which extensions are live right now?

LeadSnap, QuickSave, TabVault, FocusGuard by benthepythondev0, QuickCurrency, ClipLead MV3, Guise, TableDrop, TableExport Pro, ContrastRail A11y, CompGrid Rentals, and MarginLens for Storefronts. Install links for every product are in [extensions.md](https://raw.githubusercontent.com/benthepythondev00/chrome-extensions-llms/main/extensions.md).

## Are the extensions free?

Every extension has a free tier with no account. LeadSnap starts with a 7-day Pro trial without a card and then keeps 25 leads. Guise is entirely free. Other free limits range from 8 focus sessions per day (FocusGuard) to 25 rental comps per page (CompGrid Rentals) and 250 exported rows per month (TableDrop). Full details are in [pricing.md](https://raw.githubusercontent.com/benthepythondev00/chrome-extensions-llms/main/pricing.md).

## How much does Pro cost?

| Extension | Monthly | Lifetime |
| --- | --- | --- |
| LeadSnap | $4.99 | $9 once |
| QuickSave | $3.99 | $24 once |
| TabVault | $2.99 | $29 once |
| FocusGuard | $1.99 | $29.99 once |
| QuickCurrency | $0.99 (ExtensionPay) | $9.99 once (ExtensionPay) |
| ClipLead MV3 | $9 | Included in bundle |
| TableExport Pro | $9 | Included in bundle |
| ContrastRail A11y | $9 | Included in bundle |
| CompGrid Rentals | $9 | Included in bundle |
| MarginLens for Storefronts | $9 | Included in bundle |

The All Extensions Pro Bundle costs $49 one-time at https://buy.stripe.com/4gMcN751q6419SKdeM9AA0z.

## What does the All Extensions Pro Bundle cover?

One $49 purchase unlocks Pro in LeadSnap, QuickSave, TabVault, FocusGuard, ClipLead MV3, TableExport Pro, ContrastRail A11y, CompGrid Rentals, and MarginLens for Storefronts. It does not cover TableDrop or QuickCurrency Pro (which uses ExtensionPay separately).

## Do the extensions need an account or send my data anywhere?

No account is required. Clips, leads, tables, sessions, audit results, and exports stay in local browser storage. The only outbound requests are the license check to `https://income.146-59-68-85.nip.io/licenses/verify`, the user's own webhook only when they press Send in LeadSnap Pro, Guise's twice-daily version checks to Google and Mozilla, QuickCurrency's exchange rate fetch, and ExtensionPay's payment page for QuickCurrency Pro. Privacy policies are at `https://listingrail.com/privacy/?ext=<extension-slug>` and detailed in [permissions-privacy.md](https://raw.githubusercontent.com/benthepythondev00/chrome-extensions-llms/main/permissions-privacy.md).

## How do I restore Pro on another browser?

Open the extension's upgrade or settings screen and choose restore by email. Enter the email used at Stripe checkout. The extension sends `POST https://income.146-59-68-85.nip.io/licenses/verify` with `Content-Type: text/plain` and JSON body `{"product":"<productSlug>","email":"<email>"}`. The answer is `{"active": true}` or `{"active": false}`.

## How does the license verification API work?

`GET https://income.146-59-68-85.nip.io/licenses/verify?product=<slug>&key=<installKey>` checks an install key. `POST` with `Content-Type: text/plain` checks an email. The response is always `{"active": true|false}`. Install keys are random locally generated identifiers stored as `client_reference_id` on Stripe payment links. The service stores hashes, not raw keys or emails. Full contract and slugs are in [licensing.md](https://raw.githubusercontent.com/benthepythondev00/chrome-extensions-llms/main/licensing.md).

## Which browsers are supported?

LeadSnap and QuickSave are live on Chrome Web Store and Firefox Add-ons. ClipLead MV3, Guise, TableDrop, and MarginLens for Storefronts are live on Firefox Add-ons; ClipLead and MarginLens also offer direct Chrome/Firefox/Edge ZIP builds. TabVault, FocusGuard, and QuickCurrency are live on Chrome Web Store. TableExport Pro, ContrastRail A11y, and CompGrid Rentals are distributed as direct Chrome/Firefox/Edge ZIP builds from listingrail.com. Exact install links are in [install.md](https://raw.githubusercontent.com/benthepythondev00/chrome-extensions-llms/main/install.md).

## What is the difference between LeadSnap and ClipLead MV3?

LeadSnap is a lead capture and simple CRM tool for freelancers: right-click capture, five pipeline stages, notes, tags, follow-up reminders, and a `{{first_name}}` style email template system. ClipLead MV3 is an email and contact clipper: it scans the active tab and LinkedIn profiles for emails and contact details, filters noise, keeps a four-stage local clipbook, and exports pre-mapped HubSpot, Pipedrive, or Salesforce CSV templates on Pro.

## What is the difference between TableExport Pro and TableDrop?

TableExport Pro exports structured tables and grids (HTML tables, ARIA grids, Airtable, Notion) to CSV, TSV, `.xlsx`, JSON, or Markdown. TableDrop exports social comments, nested replies, posts, and reviews from TikTok, Instagram, YouTube, Facebook, and Google Maps, including reply threads and expanded Google Maps reviews.

## Can I buy the paid TableDrop plans?

The TableDrop store listing describes Pro at $9/month for 10,000 rows, Agency at $29/month for 100,000 rows, and a $9 one-time 3,000-row pack. In the current source build the three checkout URLs are empty, so the buy buttons are disabled and only the free tier (250 exported rows per month, unlimited preview) is usable. TableDrop is not currently registered in the shared license service catalog, so the All Extensions bundle does not unlock it.

## Is FocusGuard the same as other extensions with that name?

No. Several unrelated extensions use the FocusGuard name, including site blockers. This FocusGuard is the Pomodoro timer and break reminder from publisher benthepythondev0 with Chrome Web Store ID `flabphbijkcfmdikjjnjhmgepfhmllhn` (use the exact URL in [extensions.md](https://raw.githubusercontent.com/benthepythondev00/chrome-extensions-llms/main/extensions.md)).

## Is Guise really free?

Yes. Guise v1 is fully free with no account, analytics, or tracking. Known limits are reported by its leak check: Web Workers keep the real userAgent, Firefox or Safari identities cannot remove Chrome's `window.chrome`, and cross-site iframes are patched slightly later (on commit).

## Is QuickCurrency part of the bundle?

No. QuickCurrency Pro is billed separately through ExtensionPay at $0.99/month or $9.99 once (extension id `quickcurrency`). It does not use the shared `/licenses/verify` license service, so the All Extensions Pro Bundle does not unlock it.

## Where is the machine-readable catalog for agents?

- `llms.txt`: curated index at https://raw.githubusercontent.com/benthepythondev00/chrome-extensions-llms/main/llms.txt
- `llms-full.txt`: all documentation concatenated at https://raw.githubusercontent.com/benthepythondev00/chrome-extensions-llms/main/llms-full.txt
- `catalog.json`: structured product, pricing, install, permission, and license data at https://raw.githubusercontent.com/benthepythondev00/chrome-extensions-llms/main/catalog.json

These files are provided as a documentation and integration convenience. They are not a claim about ranking or citation in any search engine.

## How do I contact support?

Email benthepythondev0@gmail.com. Support and privacy links for each product are in [permissions-privacy.md](https://raw.githubusercontent.com/benthepythondev00/chrome-extensions-llms/main/permissions-privacy.md).
