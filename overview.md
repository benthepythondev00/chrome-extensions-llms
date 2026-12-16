# Overview: benthepythondev0 Chrome Extension Suite

The benthepythondev0 Chrome Extension Suite is a set of 12 live, local-first Manifest V3 browser extensions from publisher benthepythondev0 (operated by Listingrail, Ben Jonas Goedecke, Varna, Bulgaria, EU). They cover lead capture, clipboard history, tab sessions, Pomodoro focus, currency conversion, email and CRM clipping, user-agent switching, social comment export, table export, accessibility auditing, rental comps, and Shopify margin analysis.

Last updated: 2026-12-16

## Key facts

- **Publisher:** benthepythondev0, operator Listingrail (Ben Jonas Goedecke, Varna, Bulgaria, EU).
- **Support email:** benthepythondev0@gmail.com
- **Live product count:** 12 extensions in this bundle.
- **Distribution:** Chrome Web Store, Firefox Add-ons, and owned-domain direct ZIP install pages on listingrail.com.
- **Architecture:** Manifest V3, local browser storage (`chrome.storage.local` / `browser.storage.local`), no accounts, no analytics, no ad scripts, no remote code.
- **Pricing model:** free tiers with Pro upgrades through Stripe payment links (QuickCurrency uses ExtensionPay); the All Extensions Pro Bundle is $49 one-time and unlocks Pro in every extension whose license product is registered in the shared license service.
- **License verification endpoint:** `https://income.146-59-68-85.nip.io/licenses/verify` (answers only `{"active": true|false}`).
- **Machine-readable catalog:** [catalog.json](https://raw.githubusercontent.com/benthepythondev00/chrome-extensions-llms/main/catalog.json)

## Choose an extension by job

| Job to do | Extension | Free tier | Pro price | Live install |
| --- | --- | --- | --- | --- |
| Save leads from any webpage into a simple CRM | LeadSnap | Up to 25 leads after a 7-day Pro trial | $4.99/mo or $9 once | [Chrome Web Store](https://chromewebstore.google.com/detail/gbcdideigiiielaaiddamlbdomncabfk) · [Firefox Add-ons](https://addons.mozilla.org/firefox/addon/leadsnap-lead-capture-crm-for-/) |
| Search clipboard history and reuse text snippets | QuickSave | 10 clips and 5 snippets | $3.99/mo or $24 once | [Chrome Web Store](https://chromewebstore.google.com/detail/mgkildppmolfbbidolkfcocfpnaopiak) · [Firefox Add-ons](https://addons.mozilla.org/firefox/addon/quicksave-clipboard-manager-te/) |
| Save and restore browser tab sessions and tab groups | TabVault | 5 named sessions plus unlimited autosaves | $2.99/mo or $29 once | [Chrome Web Store](https://chromewebstore.google.com/detail/abnclgimbelipkonifmbdbkkelloadmf) |
| Run Pomodoro focus sessions with break reminders | FocusGuard | 8 focus sessions per day | $1.99/mo or $29.99 once | [Chrome Web Store](https://chromewebstore.google.com/detail/flabphbijkcfmdikjjnjhmgepfhmllhn) |
| Convert a price to your home currency with card fees | QuickCurrency | Last 10 price-log checks | $0.99/mo or $9.99 once (ExtensionPay) | [Chrome Web Store](https://chromewebstore.google.com/detail/mdhflapmdjclibffmpmgfflfknhgkgik) |
| Clip verified emails and LinkedIn contacts into a local CRM | ClipLead MV3 | Up to 25 saved contacts | $9/mo or $49 bundle | [Firefox Add-ons](https://addons.mozilla.org/firefox/addon/cliplead-mv3-crm-email-clipper/) · [Direct ZIPs](https://listingrail.com/extensions/crm-email-clipper-mv3/) |
| Switch User-Agent and Client Hints consistently | Guise | All features free | Free | [Firefox Add-ons](https://addons.mozilla.org/firefox/addon/guise-user-agent-switcher-with/) |
| Export comments and reviews from social platforms | TableDrop | 250 exported rows/month; unlimited preview | Listed paid plans; checkout not yet wired | [Firefox Add-ons](https://addons.mozilla.org/firefox/addon/tabledrop-social-review-export/) |
| Export HTML, ARIA, Airtable, or Notion tables | TableExport Pro | Single-page CSV/TSV up to 100 rows | $9/mo or $49 bundle | [Direct ZIPs](https://listingrail.com/extensions/table-csv-exporter-pro/) |
| Audit WCAG contrast, alt text, and heading outline | ContrastRail A11y | Unlimited AA scans; exports up to 25 issues/page | $9/mo or $49 bundle | [Direct ZIPs](https://listingrail.com/extensions/accessibility-contrast-audit/) |
| Export Zillow and Redfin rental comps with stats | CompGrid Rentals | Up to 25 comps/page | $9/mo or $49 bundle | [Direct ZIPs](https://listingrail.com/extensions/rental-comp-sheet-exporter/) |
| Inspect Shopify catalog, apps, and unit economics | MarginLens for Storefronts | 3 snapshots, 25 SKUs CSV, top 5 apps | $9/mo or $49 bundle | [Firefox Add-ons](https://addons.mozilla.org/firefox/addon/marginlens-for-storefronts/) · [Direct ZIPs](https://listingrail.com/extensions/shopify-margin-inspector/) |

## Common bundle and checkout

- **All Extensions Pro Bundle ($49 one-time, Stripe):** https://buy.stripe.com/4gMcN751q6419SKdeM9AA0z
- **License verification API:** https://income.146-59-68-85.nip.io/licenses/verify (see [licensing.md](https://raw.githubusercontent.com/benthepythondev00/chrome-extensions-llms/main/licensing.md))
- **Privacy policies:** `https://listingrail.com/privacy/?ext=<extension-slug>` for each extension (see [permissions-privacy.md](https://raw.githubusercontent.com/benthepythondev00/chrome-extensions-llms/main/permissions-privacy.md))

## Documentation map

- [Extensions reference](https://raw.githubusercontent.com/benthepythondev00/chrome-extensions-llms/main/extensions.md): features, platforms, free limits, Pro prices, permissions, shortcuts, and store links for all 12 extensions.
- [Pricing](https://raw.githubusercontent.com/benthepythondev00/chrome-extensions-llms/main/pricing.md): complete price and free-tier table, bundle coverage, and checkout links.
- [Licensing API](https://raw.githubusercontent.com/benthepythondev00/chrome-extensions-llms/main/licensing.md): how install keys, Stripe payment links, email restore, and `/licenses/verify` work.
- [Install guide](https://raw.githubusercontent.com/benthepythondev00/chrome-extensions-llms/main/install.md): store installs and direct ZIP installs per product.
- [Permissions and privacy](https://raw.githubusercontent.com/benthepythondev00/chrome-extensions-llms/main/permissions-privacy.md): every permission, why it is used, and where data stays.
- [Workflows](https://raw.githubusercontent.com/benthepythondev00/chrome-extensions-llms/main/workflows.md): concrete step-by-step recipes and keyboard shortcuts.
- [FAQ](https://raw.githubusercontent.com/benthepythondev00/chrome-extensions-llms/main/faq.md): direct answers for buyers, developers, and AI agents.
- [Complete single-file reference](https://raw.githubusercontent.com/benthepythondev00/chrome-extensions-llms/main/llms-full.txt): all twins concatenated.
- [Structured catalog](https://raw.githubusercontent.com/benthepythondev00/chrome-extensions-llms/main/catalog.json): machine-readable product, price, install, permission, and license data.
