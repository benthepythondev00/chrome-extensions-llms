# Chrome Extension Suite: llms.txt and Markdown Twins

Machine-readable documentation for the **benthepythondev0 Chrome Extension Suite**: 12 live, local-first Manifest V3 browser extensions for lead capture, clipboard history, tab sessions, Pomodoro focus, currency conversion, CRM and email clipping, User-Agent switching, social comment export, table export, accessibility auditing, rental comps, and Shopify margin analysis.

This repository is the agent-friendly companion to the live product listings. Start with [`llms.txt`](https://raw.githubusercontent.com/benthepythondev00/chrome-extensions-llms/main/llms.txt) for a compact index, [`llms-full.txt`](https://raw.githubusercontent.com/benthepythondev00/chrome-extensions-llms/main/llms-full.txt) for every document in one file, or [`catalog.json`](https://raw.githubusercontent.com/benthepythondev00/chrome-extensions-llms/main/catalog.json) for structured data.

Last updated: 2026-12-16

## What is in this repository

| File | Purpose |
| --- | --- |
| `llms.txt` | Compact machine-readable index with live install links and pointers to every Markdown twin |
| `llms-full.txt` | All Markdown twins concatenated for single-fetch context loading |
| `catalog.json` | Structured JSON catalog of suite metadata, 12 extensions, prices, permissions, install URLs, license slugs, and docs URLs |
| `overview.md` | Suite definition, key facts, and a choose-by-job table |
| `extensions.md` | Full reference for every extension: features, free limits, Pro prices, shortcuts, permissions, install links |
| `pricing.md` | Price table, All Extensions Pro Bundle coverage, checkout and restore flow |
| `licensing.md` | `/licenses/verify` endpoint contract, product slugs, bundle rules, request/response examples |
| `install.md` | Chrome Web Store, Firefox Add-ons, and direct ZIP install instructions |
| `permissions-privacy.md` | Per-extension permissions, local storage, outbound network requests, privacy policy links |
| `workflows.md` | Step-by-step recipes and keyboard shortcuts for each extension |
| `faq.md` | Direct answers about pricing, browser support, privacy, licensing, and product differences |
| `scripts/verify.py` | Offline consistency checks and optional live link verification |
| `tests/test_bundle.py` | Unit tests for structure, catalog schema, and deterministic `llms-full.txt` output |

## Live extensions covered

| Extension | What it does | Free tier | Pro | Install |
| --- | --- | --- | --- | --- |
| LeadSnap | Right-click lead capture and five-stage CRM pipeline | 25 leads after 7-day trial | $4.99/mo or $9 once | [Chrome Web Store](https://chromewebstore.google.com/detail/gbcdideigiiielaaiddamlbdomncabfk) · [Firefox Add-ons](https://addons.mozilla.org/firefox/addon/leadsnap-lead-capture-crm-for-/) |
| QuickSave | Clipboard history and `/shortcut` text snippets | 10 clips, 5 snippets | $3.99/mo or $24 once | [Chrome Web Store](https://chromewebstore.google.com/detail/mgkildppmolfbbidolkfcocfpnaopiak) · [Firefox Add-ons](https://addons.mozilla.org/firefox/addon/quicksave-clipboard-manager-te/) |
| TabVault | Tab session manager with tab group restore | 5 named sessions, unlimited autosaves | $2.99/mo or $29 once | [Chrome Web Store](https://chromewebstore.google.com/detail/abnclgimbelipkonifmbdbkkelloadmf) |
| FocusGuard | Pomodoro timer and break reminder | 8 sessions/day | $1.99/mo or $29.99 once | [Chrome Web Store](https://chromewebstore.google.com/detail/flabphbijkcfmdikjjnjhmgepfhmllhn) |
| QuickCurrency | Currency converter with card fee and price log | 10 price-log checks | $0.99/mo or $9.99 once via ExtensionPay | [Chrome Web Store](https://chromewebstore.google.com/detail/mdhflapmdjclibffmpmgfflfknhgkgik) |
| ClipLead MV3 | Local email and LinkedIn contact clipper with CRM CSV export | 25 saved contacts | $9/mo or $49 bundle | [Firefox Add-ons](https://addons.mozilla.org/firefox/addon/cliplead-mv3-crm-email-clipper/) · [Direct ZIPs](https://listingrail.com/extensions/crm-email-clipper-mv3/) |
| Guise | User-Agent and Client Hints switcher with leak check | All features free | Free | [Firefox Add-ons](https://addons.mozilla.org/firefox/addon/guise-user-agent-switcher-with/) |
| TableDrop | TikTok, Instagram, YouTube, Facebook, Google Maps comment and review exporter | 250 rows/month, unlimited preview | Paid plans listed; checkout disabled in current build | [Firefox Add-ons](https://addons.mozilla.org/firefox/addon/tabledrop-social-review-export/) |
| TableExport Pro | HTML, ARIA, Airtable, Notion table exporter with pagination stitching | 100 rows CSV/TSV | $9/mo or $49 bundle | [Direct ZIPs](https://listingrail.com/extensions/table-csv-exporter-pro/) |
| ContrastRail A11y | WCAG 2.2 contrast, alt-text, and heading auditor | Unlimited AA scans, 25 exported issues/page | $9/mo or $49 bundle | [Direct ZIPs](https://listingrail.com/extensions/accessibility-contrast-audit/) |
| CompGrid Rentals | Zillow and Redfin rental comps exporter with medians and $/sqft | 25 comps/page | $9/mo or $49 bundle | [Direct ZIPs](https://listingrail.com/extensions/rental-comp-sheet-exporter/) |
| MarginLens for Storefronts | Shopify catalog, app stack, and unit-economics inspector | 3 snapshots, 25 SKUs CSV, top 5 apps | $9/mo or $49 bundle | [Firefox Add-ons](https://addons.mozilla.org/firefox/addon/marginlens-for-storefronts/) · [Direct ZIPs](https://listingrail.com/extensions/shopify-margin-inspector/) |

All Extensions Pro Bundle: $49 one-time at https://buy.stripe.com/4gMcN751q6419SKdeM9AA0z (covers LeadSnap, QuickSave, TabVault, FocusGuard, ClipLead MV3, TableExport Pro, ContrastRail A11y, CompGrid Rentals, and MarginLens for Storefronts; not TableDrop or QuickCurrency).

## Licensing API

Pro state is checked at `https://income.146-59-68-85.nip.io/licenses/verify`:

- `GET /licenses/verify?product=<slug>&key=<installKey>`
- `POST /licenses/verify` with `Content-Type: text/plain` and JSON body `{"product":"<slug>","email":"<checkoutEmail>"}`
- Response is always `{"active": true|false}`.

The service stores hashes of keys and emails and returns only the active boolean. See `licensing.md` for slugs, bundle behavior, and limits.

## Install and attribution

- Store and direct ZIP install links are collected in `install.md`.
- Privacy policies are hosted under `https://listingrail.com/privacy/?ext=<extension-slug>` and listed per product in `permissions-privacy.md`.
- Support: benthepythondev0@gmail.com
- Publisher: benthepythondev0; operator: Listingrail (Ben Jonas Goedeke, Varna, Bulgaria, EU).

## Verification

```bash
python3 -m unittest discover -s tests -v
python3 scripts/verify.py --check
python3 scripts/verify.py --verify-links
```

`--check` validates the catalog schema, twin references, and `llms-full.txt` parity offline. `--verify-links` sends read-only HTTP probes (with `X-IE-Probe: 1`) to every external install, privacy, support, checkout, and license URL.

## License

MIT. See `LICENSE`.
