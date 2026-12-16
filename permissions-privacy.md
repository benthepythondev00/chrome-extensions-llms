# Permissions and Privacy

All 12 extensions in the benthepythondev0 Chrome Extension Suite are local-first. Page inspection, parsing, calculations, and export file generation run inside the browser, and no extension requires an account or includes analytics, ad scripts, telemetry pixels, or remote code.

Last updated: 2026-12-16

## Local storage

Each extension keeps its data in `chrome.storage.local` (or `browser.storage.local` in Firefox) inside the browser profile. Removing the extension clears that local data. None of the extensions sell or share personal data.

| Extension | Data kept locally | Privacy policy |
| --- | --- | --- |
| LeadSnap | Leads, notes, tags, pipeline stage, settings, install key, cached Pro state | https://listingrail.com/privacy/?ext=leadsnap |
| QuickSave | Clipboard clips, titles, favorites, snippets, settings, counters, install key, cached Pro state | https://listingrail.com/privacy/?ext=quicksave |
| TabVault | Tab URLs and titles, tab groups, window layout, session metadata, autosaves, settings | https://listingrail.com/privacy/?ext=tabvault |
| FocusGuard | Timer settings, focus session stats, theme and notification preferences | https://listingrail.com/privacy/?ext=focusguard |
| QuickCurrency | Home currency, preferences, price log, ExtensionPay state | https://listingrail.com/privacy/?ext=quickcurrency |
| ClipLead MV3 | Clipped contacts, stages, notes, export preferences, install key, cached Pro state | https://listingrail.com/privacy/?ext=crm-email-clipper-mv3 |
| Guise | Identity settings, site and TLD rules, Cloudflare-safe list, cached browser versions | https://listingrail.com/privacy/?ext=guise |
| TableDrop | Theme, export format, attribution toggle, monthly export counter, plan and pack rows, license key, latest preview table | https://listingrail.com/privacy/?ext=tabledrop |
| TableExport Pro | Export preferences, current capture session, install key, cached Pro state | https://listingrail.com/privacy/?ext=table-csv-exporter-pro |
| ContrastRail A11y | Preferences, local audit count, install key, cached Pro state | https://listingrail.com/privacy/?ext=accessibility-contrast-audit |
| CompGrid Rentals | Export settings, local comp sessions, review-prompt dismissal, install key, cached Pro state | https://listingrail.com/privacy/?ext=rental-comp-sheet-exporter |
| MarginLens for Storefronts | Margin assumptions, saved storefront snapshots, install key, cached Pro state | https://listingrail.com/privacy/?ext=shopify-margin-inspector |

## Permissions by extension

### LeadSnap
- `contextMenus`: adds the "Add to LeadSnap" right-click item.
- `storage`: stores leads, settings, counters, and pending capture form data.
- `activeTab`: reads selected text only after the user chooses "Add to LeadSnap".
- `notifications`: shows capture errors and Pro follow-up reminders.
- `alarms`: wakes the extension at a follow-up time and refreshes the due badge.
- Optional host permissions (`https://*/*`, `http://localhost/*`, `http://127.0.0.1/*`): nothing granted at install; requested only when a Pro user saves a webhook URL.
- Content script on all pages: shows only the "Lead captured" toast and reads nothing.

### QuickSave
- `storage`: stores clips, snippets, settings, and counters.
- `clipboardRead`: saves the current clipboard when the popup opens if auto-save is on.
- `clipboardWrite`: copies a clip or snippet back on click.

### TabVault
- `storage`: stores sessions, autosaves, and settings.
- `tabs`: reads open tabs and reopens them.
- `tabGroups`: saves and restores Chrome tab groups.
- `alarms`: drives autosave and daily backup timers.
- `contextMenus`: adds "Save selected tabs to TabVault".
- `downloads` (optional): requested only when the user enables the daily backup file.

### FocusGuard
- `storage`: saves timer settings and statistics.
- `alarms`: runs the timer in the background so break reminders fire with the tab closed.
- `notifications`: shows the alert when a focus session or break ends.

### QuickCurrency
- `storage`: stores home currency, preferences, and the price log.
- Content script on `https://extensionpay.com/*` only: lets ExtensionPay report a finished Pro payment. The popup fetches exchange rates from cdn.jsdelivr.net with currency-api.pages.dev as fallback.

### ClipLead MV3
- `storage`: persists contacts, stages, export settings, install key, and cached Pro state.
- `activeTab`: reads the active tab only on click or `Alt+Shift+C`.
- `scripting`: injects the local contact scanner on demand without `<all_urls>`.
- `clipboardWrite`: copies emails or TSV rows only on Copy.
- `downloads`: saves requested CSV, JSON, or vCard files locally.
- Host permission `https://*.linkedin.com/*`: passive read-on-demand profile listener on LinkedIn tabs, with no page overlays or page-load mutations.

### Guise
- `declarativeNetRequest`: rewrites User-Agent and Client Hint request headers and sets the short-lived `__guise` profile cookie on documents.
- `scripting`: commit-time navigator patch fallback, leak check, and Cloudflare challenge check.
- `webNavigation`: applies per-site rules on page or frame load and detects challenge pages.
- `storage`: settings, site rules, and cached browser versions.
- `alarms`: refreshes version feeds every 12 hours.
- Host permission `<all_urls>`: header rewriting and page patching on sites the user chooses.

### TableDrop
- `activeTab`: reads the current tab's URL and DOM only after clicking the toolbar icon.
- `scripting`: runs the local DOM scanner on the active tab when Scan page is clicked.
- `storage`: theme, export format, attribution toggle, monthly count, plan and pack rows, license key, latest preview table.

### TableExport Pro
- `storage`: export preferences, local capture session, install key, cached Pro state.
- `activeTab`: reads table DOM on the active tab only on click or `Alt+Shift+E`.
- `scripting`: injects the local DOM extractor on demand.
- `downloads`: writes requested CSV, XLSX, JSON, or Markdown files.
- Host permissions `https://*.airtable.com/*` and `https://*.notion.so/*`: passive message listeners for virtualized tables, with no DOM changes on load.

### ContrastRail A11y
- `storage`: preferences, local audit count, install key, cached Pro state.
- `activeTab`: reads the active tab only on click or `Alt+Shift+A`.
- `scripting`: injects the local WCAG audit function and optional highlight ring on demand.
- `downloads`: saves requested CSV, Markdown, or JSON reports.
- No host permissions and no persistent content scripts.

### CompGrid Rentals
- `storage`: export settings, local comp sessions, review-prompt dismissal, install key, cached Pro state.
- `activeTab`: scans the active tab only on click or `Alt+Shift+R`.
- `scripting`: injects the local comp extractor on demand.
- `downloads`: saves requested CSV, XLSX, or JSON files.
- Host permissions `https://*.zillow.com/*` and `https://*.redfin.com/*`: passive read-on-demand extraction of visible listings and embedded listing JSON.

### MarginLens for Storefronts
- `storage`: cost assumptions, storefront snapshots, install key, cached Pro state.
- `activeTab`: reads the active tab only on click or `Alt+Shift+M`.
- `scripting`: injects the read-only storefront probe on demand.
- `downloads`: saves requested CSV or JSON catalog files.
- Host permission `https://*.myshopify.com/*`: passive storefront readiness detection and optional user-toggled inline margin tag.

## Network requests made by the extensions

| Extension | Outbound requests |
| --- | --- |
| LeadSnap | License check to `income.146-59-68-85.nip.io/licenses/verify`; optional POST to the user's own webhook URL only when the user presses Send |
| QuickSave | License check to `income.146-59-68-85.nip.io/licenses/verify` |
| TabVault | License check to `income.146-59-68-85.nip.io/licenses/verify` |
| FocusGuard | License check to `income.146-59-68-85.nip.io/licenses/verify` |
| QuickCurrency | Exchange rates from cdn.jsdelivr.net (fallback currency-api.pages.dev); ExtensionPay payment page |
| ClipLead MV3 | License check to `income.146-59-68-85.nip.io/licenses/verify` |
| Guise | Current browser version numbers from versionhistory.googleapis.com and product-details.mozilla.org every 12 hours |
| TableDrop | License check to `income.146-59-68-85.nip.io/licenses/verify` |
| TableExport Pro | License check to `income.146-59-68-85.nip.io/licenses/verify` |
| ContrastRail A11y | License check to `income.146-59-68-85.nip.io/licenses/verify` |
| CompGrid Rentals | License check to `income.146-59-68-85.nip.io/licenses/verify` |
| MarginLens for Storefronts | License check to `income.146-59-68-85.nip.io/licenses/verify` |

License checks send only the product slug and a random local install key (GET) or the checkout email the user enters to restore a purchase (POST body). The service stores hashes, not raw keys or emails, and returns only `{"active": true|false}`.

## Operator and contact

Operator: Listingrail (Ben Jonas Goedecke, Varna, Bulgaria, EU). Support email: benthepythondev0@gmail.com
