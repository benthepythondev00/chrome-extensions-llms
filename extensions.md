# Extension Reference: All 12 Live Extensions

This page documents each live extension in the benthepythondev0 Chrome Extension Suite: what it does, where to install it, free limits, Pro pricing, shortcuts, and permissions. All products run locally in the browser and require no account for the free tier.

Last updated: 2026-12-16

## Summary table

| Extension | Category | Browsers | Free | Pro | License product |
| --- | --- | --- | --- | --- | --- |
| LeadSnap | Lead capture and CRM | Chrome, Firefox | 25 leads after 7-day trial | $4.99/mo or $9 once | `leadsnap` |
| QuickSave | Clipboard history and snippets | Chrome, Firefox | 10 clips, 5 snippets | $3.99/mo or $24 once | `quicksave` |
| TabVault | Tab session manager | Chrome | 5 named sessions, unlimited autosaves | $2.99/mo or $29 once | `tabvault` |
| FocusGuard | Pomodoro timer and breaks | Chrome | 8 sessions/day | $1.99/mo or $29.99 once | `focusguard` |
| QuickCurrency | Currency converter | Chrome | 10 price-log checks | $0.99/mo or $9.99 once via ExtensionPay | none (ExtensionPay) |
| ClipLead MV3 | Email clipper and local CRM | Firefox, Chrome ZIP | 25 saved contacts | $9/mo or $49 bundle | `clipleadmv3` |
| Guise | User-Agent and Client Hints switcher | Firefox | All features | Free | none |
| TableDrop | Social comments and reviews exporter | Firefox, Chrome build | 250 exported rows/mo, unlimited preview | Listed Pro $9/mo, Agency $29/mo, $9 pack; checkout disabled in current build | `tabledrop`, `tabledrop_agency`, `tabledrop_pack` |
| TableExport Pro | Table exporter | Chrome, Firefox, Edge ZIP | 100 rows single-page CSV/TSV | $9/mo or $49 bundle | `tableexport` |
| ContrastRail A11y | Accessibility auditor | Chrome, Firefox, Edge ZIP | Unlimited AA scans, 25 exported issues/page | $9/mo or $49 bundle | `contrastraila11y` |
| CompGrid Rentals | Real estate rental comps exporter | Chrome, Firefox, Edge ZIP | 25 comps/page | $9/mo or $49 bundle | `compgridrentals` |
| MarginLens for Storefronts | Shopify storefront and margin inspector | Firefox, Chrome ZIP | 3 snapshots, 25 SKUs CSV, top 5 apps | $9/mo or $49 bundle | `marginlensforstorefronts` |

The All Extensions Pro Bundle ($49 one-time) is at https://buy.stripe.com/4gMcN751q6419SKdeM9AA0z and covers every Pro product in the table billed through the shared license service: LeadSnap, QuickSave, TabVault, FocusGuard, ClipLead MV3, TableExport Pro, ContrastRail A11y, CompGrid Rentals, and MarginLens for Storefronts. It does not cover TableDrop or QuickCurrency; Guise is free.

## LeadSnap - Lead Capture & Simple CRM for Freelancers

LeadSnap saves names, emails, phone numbers, companies, LinkedIn profiles, and websites from pages you select, then tracks them in a list view or a five-stage pipeline (New, Contacted, Proposal, Won, Lost).

- **Install:** [Chrome Web Store](https://chromewebstore.google.com/detail/gbcdideigiiielaaiddamlbdomncabfk) or [Firefox Add-ons](https://addons.mozilla.org/firefox/addon/leadsnap-lead-capture-crm-for-/)
- **Free:** Up to 25 saved leads after a 7-day Pro trial without a card; pipeline, notes, tags, search, and CSV/JSON export. Saved leads remain readable and exportable at the limit.
- **Pro ($4.99/month or $9 once):** Unlimited leads, duplicate finder with one-click merge (email, profile link, or name plus company), email templates with `{{first_name}}`, `{{company}}`, `{{source}}`, follow-up dates and reminder notifications, deal value and address fields, and an optional webhook to Zapier, Make, or n8n.
- **Pay:** [Monthly Stripe link](https://buy.stripe.com/9B66oJ2Ti2RP3umeiQ9AA08) · [Lifetime Stripe link](https://buy.stripe.com/fZueVf2TieAx3um2A89AA09) · [All Extensions Bundle](https://buy.stripe.com/4gMcN751q6419SKdeM9AA0z)
- **Permissions:** `contextMenus`, `storage`, `activeTab`, `notifications`, `alarms`; optional host permissions for webhook URLs are requested only when a Pro user saves one.
- **Privacy:** Leads stay in `chrome.storage.local`; data is sent only when the user presses Send to their own webhook. Policy: https://listingrail.com/privacy/?ext=leadsnap

## QuickSave - Clipboard Manager & Text Snippets

QuickSave saves copied text, detects links, emails, phone numbers, and code, supports searchable custom titles and starred favorites, and lets you store reusable snippets under short names.

- **Install:** [Chrome Web Store](https://chromewebstore.google.com/detail/mgkildppmolfbbidolkfcocfpnaopiak) or [Firefox Add-ons](https://addons.mozilla.org/firefox/addon/quicksave-clipboard-manager-te/)
- **Free:** 10 clipboard items and 5 text snippets forever, with search, starring, undo, dark mode, and JSON export.
- **Pro ($3.99/month or $24 once):** Unlimited clipboard items and unlimited snippets. Folder organization and cloud sync are marked coming soon and are not part of the current feature set.
- **Pay:** [Monthly Stripe link](https://buy.stripe.com/eVq9AV9hG8c91me3Ec9AA0a) · [Lifetime Stripe link](https://buy.stripe.com/bJe5kFbpOdwt9SK4Ig9AA0b) · [All Extensions Bundle](https://buy.stripe.com/4gMcN751q6419SKdeM9AA0z)
- **Permissions:** `storage`, `clipboardRead`, `clipboardWrite`. No host permissions.
- **Privacy:** Clips and snippets stay in local extension storage; the only external call is the license check. Policy: https://listingrail.com/privacy/?ext=quicksave

## TabVault - Session Manager & Tab Organizer

TabVault autosaves open tabs on a timer and when a window closes, and restores sessions with Chrome tab groups, names, colors, and collapsed state.

- **Install:** [Chrome Web Store](https://chromewebstore.google.com/detail/abnclgimbelipkonifmbdbkkelloadmf)
- **Free:** 5 named sessions with unlimited autosaves, tab group restore, autosave every 5 to 60 minutes (15 default), last 10 autosaves kept by default (up to 50), right-click save selected tabs (Chrome 150+), optional daily JSON backup in Downloads/TabVault, full-text search, JSON export/import, and light/dark themes.
- **Pro ($2.99/month or $29 once):** Unlimited named sessions, workspaces, automatic backups of every saved session, and priority support.
- **Pay:** [Monthly Stripe link](https://buy.stripe.com/28E7sN1Pe1NL1me5Mk9AA0G) · [Lifetime Stripe link](https://buy.stripe.com/aFa14p1Pe8c9aWO4Ig9AA0x) · [All Extensions Bundle](https://buy.stripe.com/4gMcN751q6419SKdeM9AA0z)
- **Permissions:** `storage`, `tabs`, `tabGroups`, `alarms`, `contextMenus`; `downloads` is optional and requested only when the daily backup file is enabled.
- **Privacy:** Sessions, autosaves, and settings stay local. Policy: https://listingrail.com/privacy/?ext=tabvault

## FocusGuard by benthepythondev0 - Pomodoro

FocusGuard is the Pomodoro timer and break reminder published by benthepythondev0 (Chrome Web Store ID `flabphbijkcfmdikjjnjhmgepfhmllhn`). Other extensions with the same name are unrelated.

- **Install:** [Chrome Web Store](https://chromewebstore.google.com/detail/flabphbijkcfmdikjjnjhmgepfhmllhn)
- **Free:** 8 focus sessions per day with all timer settings, unlimited breaks, pause/resume, notifications, and dark mode. Defaults are 25-minute focus, 5-minute short break, 15-minute long break; focus runs 1 to 120 minutes, short break 1 to 30, long break 1 to 60, long-break cadence 1 to 10 sessions (default 4).
- **Pro ($1.99/month or $29.99 once):** Unlimited focus sessions, detailed weekly statistics and daily averages, and priority support.
- **Pay:** [Monthly Stripe link](https://buy.stripe.com/aFadRb2Ti0JH4yqdeM9AA0u) · [Lifetime Stripe link](https://buy.stripe.com/3cIcN73Xm1NL2qi5Mk9AA0v) · [All Extensions Bundle](https://buy.stripe.com/4gMcN751q6419SKdeM9AA0z)
- **Permissions:** `storage`, `alarms`, `notifications`. Break alerts fire through alarms and notifications even when the tab is closed.
- **Privacy:** Timer settings and stats stay local. Policy: https://listingrail.com/privacy/?ext=focusguard

## QuickCurrency - Fast Currency Converter

QuickCurrency converts a typed price into a saved home currency and adds a card foreign transaction fee of 0%, 1.75%, or 3%.

- **Install:** [Chrome Web Store](https://chromewebstore.google.com/detail/mdhflapmdjclibffmpmgfflfknhgkgik)
- **Free:** All conversion and fee features, with the price log keeping the last 10 checks.
- **Pro ($0.99/month or $9.99 once via ExtensionPay):** Price log keeps 500 checks. QuickCurrency uses ExtensionPay (extension id `quickcurrency`), not the shared `/licenses/verify` service, so the All Extensions Pro Bundle does not unlock it.
- **Permissions:** `storage`; a content script on `https://extensionpay.com/*` only for the ExtensionPay payment callback. Rates come from the free fawazahmed0 currency API via cdn.jsdelivr.net with currency-api.pages.dev as fallback.
- **Privacy:** Price log and settings stay local; no account, no analytics. Policy: https://listingrail.com/privacy/?ext=quickcurrency

## ClipLead MV3: CRM & Email Clipper

ClipLead MV3 extracts verified emails and LinkedIn contact details from the active tab into a deduplicated local CRM clipbook with four pipeline stages.

- **Install:** [Firefox Add-ons](https://addons.mozilla.org/firefox/addon/cliplead-mv3-crm-email-clipper/) or the [direct install page](https://listingrail.com/extensions/crm-email-clipper-mv3/) with Chrome, Firefox, and Edge ZIP builds.
- **Free:** Unlimited active-tab scans, extraction from `mailto:`, JSON-LD, and visible text, noise filtering for telemetry hashes and `noreply@` mailboxes, clipboard email copy, TSV paste, up to 25 saved contacts, and standard CSV export with UTF-8 BOM and formula-injection guard.
- **Pro ($9/month or $49 All Extensions Bundle):** Unlimited saved contacts, pre-mapped HubSpot, Pipedrive, and Salesforce CSV templates, JSON export, and RFC 6350 vCard (`.vcf`) export.
- **Pay:** [Monthly Stripe link](https://buy.stripe.com/eVq7sNdxW9gd0iaa2A9AA0J) · [All Extensions Bundle](https://buy.stripe.com/4gMcN751q6419SKdeM9AA0z)
- **Shortcut:** `Alt+Shift+C` clips the active tab's primary contact.
- **Permissions:** `storage`, `activeTab`, `scripting`, `clipboardWrite`, `downloads`; host permission `https://*.linkedin.com/*` for passive read-on-demand profile scanning.
- **Privacy:** Contacts stay in local browser storage. Policy: https://listingrail.com/privacy/?ext=crm-email-clipper-mv3

## Guise: User-Agent Switcher with Client Hints

Guise changes the User-Agent header and Client Hints headers together and patches `navigator.userAgent`, `platform`, `vendor`, and `navigator.userAgentData` before page scripts run.

- **Install:** [Firefox Add-ons](https://addons.mozilla.org/firefox/addon/guise-user-agent-switcher-with/)
- **Price:** Free. There is no account, analytics, or tracking.
- **Presets:** Chrome, Edge, Firefox, and Safari on Windows, macOS, Linux, Android, and iPhone, refreshed every 12 hours from Google and Mozilla version feeds.
- **Rules:** Per-domain or whole-TLD rules (`example.de`, `shop.co.uk`, `.fr`), "real browser here" exceptions, and Cloudflare-safe mode that pauses spoofing on challenge pages with one-click undo.
- **Leak check:** Compares the page's visible userAgent, platform, vendor, userAgentData, high-entropy versions, a fresh iframe, a Web Worker, and `window.chrome` against the selected identity. Known limits: Web Workers keep the real userAgent, Firefox or Safari identities cannot remove Chrome's `window.chrome`, and cross-site iframes are patched on commit.
- **Permissions:** `declarativeNetRequest`, `scripting`, `webNavigation`, `storage`, `alarms`; host permission `<all_urls>` is required so rules can apply to any chosen site.
- **Privacy:** Settings and rules stay local; the only self-initiated requests are version checks to Google and Mozilla every 12 hours. Policy: https://listingrail.com/privacy/?ext=guise

## TableDrop: Social & Review Exporter

TableDrop exports comments, nested replies, posts, and reviews from TikTok, Instagram, YouTube, Facebook, and Google Maps on the active tab to CSV, Excel (`.xlsx`), or JSON.

- **Install:** [Firefox Add-ons](https://addons.mozilla.org/firefox/addon/tabledrop-social-review-export/). Landing page: https://benthepythondev00.github.io/tabledrop-extension/ · Support: https://benthepythondev00.github.io/tabledrop-extension/support.html
- **Free:** Unlimited row preview and 250 exported rows per month at $0. Allowance is counted only when Download is clicked.
- **Paid plans as listed:** Pro $9/month for 10,000 rows, Agency $29/month for 100,000 rows, and a $9 one-time 3,000-row pack that never expires. In the current source build the Stripe checkout URLs are empty, so the buy buttons are disabled and only the free tier is usable. TableDrop is not currently registered in the shared license service catalog, so the All Extensions bundle does not unlock it.
- **Features:** Opens collapsed reply threads and truncated text on every tier, captures `parent_id` and `reply_depth`, expands Google Maps "More" text in any page language, deduplicates stable IDs, and supports pause/resume/stop.
- **Permissions:** `activeTab`, `scripting`, `storage`. No host permissions and no content scripts on page load.
- **Privacy:** All page scanning and export file generation happen locally. Policy: https://listingrail.com/privacy/?ext=tabledrop

## TableExport Pro: Paginated Table to CSV

TableExport Pro detects HTML tables, ARIA data grids, Airtable grids, and Notion database tables and exports them to CSV, TSV, `.xlsx`, JSON, or Markdown.

- **Install:** [Direct install page](https://listingrail.com/extensions/table-csv-exporter-pro/) with Chrome, Firefox, and Edge ZIP builds.
- **Free:** Single-page CSV download and clipboard TSV copy up to 100 rows, with no account.
- **Pro ($9/month or $49 All Extensions Bundle):** Unlimited rows, multi-page Append page and Auto-Paginate Next-button stitching that strips repeated headers and deduplicates overlapping rows, and native Excel (`.xlsx`), JSON, and Markdown exports.
- **Pay:** [Monthly Stripe link](https://buy.stripe.com/9B63cx0La1NL4yq5Mk9AA0H) · [All Extensions Bundle](https://buy.stripe.com/4gMcN751q6419SKdeM9AA0z)
- **Shortcut:** `Alt+Shift+E` exports the active tab's primary table to CSV and shows the captured row count in the toolbar badge.
- **Permissions:** `storage`, `activeTab`, `scripting`, `downloads`; host permissions for `https://*.airtable.com/*` and `https://*.notion.so/*` register passive read-on-demand listeners.
- **Privacy:** Table detection, stitching, and exports run locally. Policy: https://listingrail.com/privacy/?ext=table-csv-exporter-pro

## ContrastRail A11y: WCAG 2.2 Color Contrast, Alt Text & Heading Auditor

ContrastRail A11y audits WCAG 2.2 color contrast with RGBA alpha compositing, missing or suspicious alt text, and H1-H6 heading hierarchy on the active tab.

- **Install:** [Direct install page](https://listingrail.com/extensions/accessibility-contrast-audit/) with Chrome, Firefox, and Edge ZIP builds.
- **Free:** Unlimited live WCAG 2.2 AA page scans, one-click auto-fix hex copy, element highlighting, and CSV or Markdown exports up to 25 issues per page.
- **Pro ($9/month or $49 All Extensions Bundle):** Unlimited CSV and Markdown rows, structured JSON audit reports, and WCAG 2.2 AAA strict presets.
- **Pay:** [Monthly Stripe link](https://buy.stripe.com/aFa7sN9hG8c96GyfmU9AA13) · [All Extensions Bundle](https://buy.stripe.com/4gMcN751q6419SKdeM9AA0z)
- **Shortcut:** `Alt+Shift+A` runs the local audit.
- **Permissions:** `storage`, `activeTab`, `scripting`, `downloads`. Zero content scripts on page load and zero host permissions.
- **Privacy:** All contrast math, alt checks, heading extraction, and file generation run locally. Policy: https://listingrail.com/privacy/?ext=accessibility-contrast-audit

## CompGrid Rentals: Zillow & Redfin Rental Comp Sheet Exporter

CompGrid Rentals extracts rental comps from Zillow and Redfin search results, saved favorites, and detail pages into CSV, Excel (`.xlsx`), TSV, or JSON.

- **Install:** [Direct install page](https://listingrail.com/extensions/rental-comp-sheet-exporter/) with Chrome, Firefox, and Edge ZIP builds.
- **Free:** Up to 25 comps per page exported to RFC-4180 CSV (UTF-8 BOM plus formula-injection protection) or clipboard TSV.
- **Pro ($9/month or $49 All Extensions Bundle):** Unlimited rows, multi-page and cross-portal Append stitching with normalized-address deduplication, two-sheet `.xlsx` with a Summary Stats tab, and JSON export.
- **Pay:** [Monthly Stripe link](https://buy.stripe.com/9B6fZj8dC8c92qi8Yw9AA0Z) · [All Extensions Bundle](https://buy.stripe.com/4gMcN751q6419SKdeM9AA0z)
- **Shortcut:** `Alt+Shift+R` scans the active Zillow or Redfin tab.
- **Permissions:** `storage`, `activeTab`, `scripting`, `downloads`; host permissions for `https://*.zillow.com/*` and `https://*.redfin.com/*` register passive read-on-demand extraction.
- **Privacy:** Parsing, deduplication, and export generation run locally; listing data never leaves the browser. Not affiliated with Zillow or Redfin. Policy: https://listingrail.com/privacy/?ext=rental-comp-sheet-exporter

## MarginLens for Storefronts: Shopify Margin, Catalog & App Inspector

MarginLens for Storefronts inspects a Shopify storefront's catalog pricing, active theme, and 40+ app and pixel signatures, then calculates net profit, Shopify fees, max CPA, and break-even ROAS locally.

- **Install:** [Firefox Add-ons](https://addons.mozilla.org/firefox/addon/marginlens-for-storefronts/) or the [direct install page](https://listingrail.com/extensions/shopify-margin-inspector/) with Chrome, Firefox, and Edge ZIP builds.
- **Free:** Unlimited margin calculations, top 5 app detection, up to 25 SKUs exported to formula-safe UTF-8 CSV, and up to 3 saved local storefront snapshots.
- **Pro ($9/month or $49 All Extensions Bundle):** Full 250-SKU CSV and JSON catalog exports, best-seller feed sorting, complete 40+ app-stack detection, and unlimited local snapshots.
- **Pay:** [Monthly Stripe link](https://buy.stripe.com/28E00l2TieAxaWOb6E9AA0I) · [All Extensions Bundle](https://buy.stripe.com/4gMcN751q6419SKdeM9AA0z)
- **Shortcut:** `Alt+Shift+M` inspects the active Shopify storefront.
- **Permissions:** `storage`, `activeTab`, `scripting`, `downloads`; host permission `https://*.myshopify.com/*` for passive storefront readiness detection.
- **Privacy:** Catalog data, cost assumptions, and snapshots stay in local browser storage. Policy: https://listingrail.com/privacy/?ext=shopify-margin-inspector
