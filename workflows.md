# Workflows and Recipes

Concrete ways to use each extension in the benthepythondev0 Chrome Extension Suite. Every recipe stays inside the browser and needs no account on the free tier.

Last updated: 2026-12-16

## LeadSnap: capture and follow up on a freelance lead

1. Install LeadSnap from the [Chrome Web Store](https://chromewebstore.google.com/detail/gbcdideigiiielaaiddamlbdomncabfk) or [Firefox Add-ons](https://addons.mozilla.org/firefox/addon/leadsnap-lead-capture-crm-for-/).
2. Select text on a company site or profile and right-click, then choose **Add to LeadSnap**.
3. Check the parsed name, email, phone, LinkedIn, and website in the capture form and save.
4. In the popup, move the lead through **New → Contacted → Proposal → Won/Lost**, add notes and tags, or search the list view.
5. Use **Export** for CSV (UTF-8 BOM) or JSON. Free keeps up to 25 leads after the 7-day Pro trial; Pro adds duplicate merging, follow-up reminders, email templates, deal value and address fields, and an optional webhook to Zapier, Make, or n8n (sent only when you press Send).

## QuickSave: find a copied link and reuse a signature

1. Copy text as usual; QuickSave saves it when you open the popup with auto-save clipboard enabled.
2. Open QuickSave and search by text or by an optional title you give a clip; star important clips so clearing history keeps them.
3. Click any clip to copy it back; use the Snippets tab to create short names such as `/sig` and copy them in one click.
4. Free keeps 10 clipboard items and 5 snippets; Pro removes both limits. JSON export is available from the popup.

## TabVault: recover a closed window or save a client research session

1. Let TabVault autosave every 15 minutes (adjust from 5 to 60) and on window close; it keeps the last 10 autosaves by default (up to 50).
2. Open the popup and restore any autosave, or keep it as a named session. Tab groups come back with their names, colors, and collapsed state.
3. On Chrome 150+, right-click a tab and choose **Save selected tabs to TabVault**.
4. Free keeps 5 named sessions plus unlimited autosaves; Pro adds unlimited named sessions, workspaces, and automatic backups of every saved session.
5. For reinstall safety, enable the optional daily JSON backup in Downloads/TabVault and use Import after reinstalling.

## FocusGuard: run 25/5 Pomodoro sessions with closed-tab reminders

1. Click the FocusGuard toolbar icon and press **Start** for a 25-minute focus session.
2. Take a 5-minute short break, or a 15-minute long break after every 4 sessions by default. Settings allow focus 1 to 120 minutes, short break 1 to 30, long break 1 to 60, long-break cadence 1 to 10, and optional auto-start.
3. Break alerts arrive through Chrome alarms and notifications even when the tab is closed.
4. Free allows 8 focus sessions per day; Pro ($1.99/month or $29.99 once) removes the daily limit and unlocks detailed weekly statistics.

## QuickCurrency: check what a foreign price costs at home

1. Set your home currency once in Settings.
2. Enter the price you see and pick its currency. The popup shows the converted amount in your home currency and the rate it used.
3. Choose the card foreign transaction fee: none, 1.75%, or 3%, and the total updates to match your card statement more closely.
4. Save checks to the price log to see daily totals and a 7-day total. Free keeps the last 10 checks; Pro keeps 500 for $0.99/month or $9.99 once via ExtensionPay.

## ClipLead MV3: turn a company page into a CRM CSV row

1. Open a company contact page or LinkedIn profile and click the ClipLead icon, or press `Alt+Shift+C`.
2. Review clipped name, company, phone, email, and inferred email pattern; noise such as `noreply@`, `@2x.png`, and tracking hashes is filtered automatically.
3. Set the pipeline stage (New, Outreach, Replied, Qualified) and save; repeat clips are deduplicated by email or LinkedIn URL.
4. Export standard CSV with UTF-8 BOM and formula-injection guard for free (up to 25 saved contacts). Pro adds unlimited contacts, HubSpot, Pipedrive, or Salesforce CSV templates, JSON export, and vCard (.vcf) export.

## Guise: test a site as Chrome on Android, then keep your bank on the real browser

1. Pick a preset (Chrome, Edge, Firefox, or Safari on Windows, macOS, Linux, Android, or iPhone). Presets refresh version numbers every 12 hours.
2. Add a site rule for one domain or a TLD (for example `example.de` or `.fr`), or set "real browser here" for banking and login sites.
3. Leave **Cloudflare-safe mode** on: challenge domains always see the real browser, and a site showing a "Just a moment" page while spoofed is paused automatically with one-click undo.
4. Open the popup and press **Leak check this page** to compare userAgent, platform, vendor, userAgentData, high-entropy versions, a fresh iframe, a Web Worker, and `window.chrome` against the chosen identity. Web Workers keep the real userAgent and Firefox or Safari identities cannot hide `window.chrome`.

## TableDrop: export a YouTube comment thread with replies

1. Open a YouTube, TikTok, Instagram, Facebook, or Google Maps page and click the TableDrop toolbar icon.
2. Click **Scan page**; TableDrop scrolls and opens collapsed reply threads and truncated text, recording `parent_id` and `reply_depth` for replies.
3. Preview rows (unlimited on every tier), pause/resume/stop as needed, then choose CSV (UTF-8 BOM), Excel (`.xlsx`), or JSON and click **Download**.
4. The free tier exports up to 250 rows per month at $0. Allowance is counted only at download. The listing describes paid Pro, Agency, and 3,000-row pack plans, but the current source has no checkout URLs wired, so only the free tier is usable in this build.

## TableExport Pro: stitch a paginated table into one CSV

1. Open a page with an HTML table, ARIA grid, Airtable grid, or Notion database table.
2. Click the TableExport Pro icon or press `Alt+Shift+E` to export the primary table to CSV; the toolbar badge shows captured rows.
3. Configure delimiter (`,` `;` or tab), UTF-8 BOM, formula-injection guard (`=`, `+`, `-`, `@`), deduplication, and header options.
4. Free exports single-page CSV or clipboard TSV up to 100 rows. Pro ($9/month or $49 bundle) unlocks unlimited rows, **Append page** and **Auto-paginate** Next-button stitching that strips repeated headers, and native `.xlsx`, JSON, and Markdown exports.

## ContrastRail A11y: audit a page and copy a passing color

1. Open the page and press `Alt+Shift+A` or click the ContrastRail A11y icon. Nothing runs in the background and there are no host permissions.
2. In the Contrast tab, inspect WCAG 2.2 AA (4.5:1 normal, 3:1 large) and AAA (7:1 / 4.5:1) ratios with RGBA alpha compositing, and click the nearest passing hex color to copy it.
3. Switch to **Alt Text** to list missing alt attributes and raw filenames while ignoring decorative `alt=""` images, or **Headings** to inspect the H1-H6 outline, skipped levels, and empty headings.
4. Export CSV or Markdown up to 25 issues per page for free; Pro ($9/month or $49 bundle) adds unlimited rows, JSON reports, and AAA strict presets.

## CompGrid Rentals: compare Zillow and Redfin comps in one sheet

1. Open a Zillow or Redfin rental search, saved favorites list, or property detail page and click the icon or press `Alt+Shift+R`.
2. Filter bedrooms (All, 0-1 bd, 2 bd, 3+ bd) and read live Median Rent, Median $/sqft, and P25-P75 spread; each comp includes Rent/Sqft and Rent/Bed.
3. Export up to 25 comps per page to CSV or clipboard TSV for free.
4. Pro ($9/month or $49 bundle) unlocks unlimited rows, cross-page and cross-portal **Append page** stitching with normalized-address deduplication, a two-sheet `.xlsx` with a Summary Stats tab, and JSON export.

## MarginLens for Storefronts: calculate net profit on a Shopify product

1. Open any Shopify storefront and press `Alt+Shift+M` or click the MarginLens icon.
2. Review the active theme, shop currency, installed apps and pixels, catalog price distribution, compare-at discount rate, variant counts, newest launches, and best sellers.
3. Select a product from the catalog or enter a retail price, then set landed COGS, shipping, Shopify fee tier (Basic, Grow, Advanced, Plus, or custom), target CPA, and return reserve.
4. Read net profit per unit, gross and net margin, break-even ROAS, and maximum allowable CPA. Save up to 3 local storefront snapshots free; Pro ($9/month or $49 bundle) unlocks full 250-SKU CSV and JSON exports, best-seller sorting, complete 40+ app detection, and unlimited snapshots.
