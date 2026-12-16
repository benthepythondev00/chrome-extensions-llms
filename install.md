# Install Guide

This guide lists every live install surface in the benthepythondev0 Chrome Extension Suite and explains how to install from a store or from an owned-domain direct ZIP page.

Last updated: 2026-12-16

## Install from the Chrome Web Store

These extensions have live Chrome Web Store listings:

1. LeadSnap: https://chromewebstore.google.com/detail/gbcdideigiiielaaiddamlbdomncabfk
2. QuickSave: https://chromewebstore.google.com/detail/mgkildppmolfbbidolkfcocfpnaopiak
3. TabVault: https://chromewebstore.google.com/detail/abnclgimbelipkonifmbdbkkelloadmf
4. FocusGuard by benthepythondev0: https://chromewebstore.google.com/detail/flabphbijkcfmdikjjnjhmgepfhmllhn
5. QuickCurrency: https://chromewebstore.google.com/detail/mdhflapmdjclibffmpmgfflfknhgkgik

Open the listing in Chrome or a Chromium browser, click **Add to Chrome**, confirm the permissions prompt, then pin the extension from the toolbar puzzle menu.

## Install from Firefox Add-ons

These extensions have live public Firefox Add-ons (AMO) listings:

1. LeadSnap: https://addons.mozilla.org/firefox/addon/leadsnap-lead-capture-crm-for-/
2. QuickSave: https://addons.mozilla.org/firefox/addon/quicksave-clipboard-manager-te/
3. ClipLead MV3: https://addons.mozilla.org/firefox/addon/cliplead-mv3-crm-email-clipper/
4. Guise: https://addons.mozilla.org/firefox/addon/guise-user-agent-switcher-with/
5. TableDrop: https://addons.mozilla.org/firefox/addon/tabledrop-social-review-export/
6. MarginLens for Storefronts: https://addons.mozilla.org/firefox/addon/marginlens-for-storefronts/

Open the listing in Firefox (140 or newer), click **Add to Firefox**, approve the permission prompt, then pin the extension from the toolbar puzzle menu.

## Install from an owned-domain direct ZIP page

Five extensions also publish browser-specific ZIP builds from listingrail.com:

1. ClipLead MV3: https://listingrail.com/extensions/crm-email-clipper-mv3/
2. TableExport Pro: https://listingrail.com/extensions/table-csv-exporter-pro/
3. ContrastRail A11y: https://listingrail.com/extensions/accessibility-contrast-audit/
4. CompGrid Rentals: https://listingrail.com/extensions/rental-comp-sheet-exporter/
5. MarginLens for Storefronts: https://listingrail.com/extensions/shopify-margin-inspector/

Each product page offers Chrome, Firefox, and Edge
ZIP downloads, plus a checksums file on pages that publish one.

### Load a Chrome or Edge ZIP build

1. Download the Chrome or Edge ZIP from the product page and unzip it into a permanent folder.
2. Open `chrome://extensions` in Chrome (or `edge://extensions` in Edge).
3. Turn on **Developer mode**.
4. Click **Load unpacked** and select the unzipped folder that contains `manifest.json`.
5. Pin the extension from the toolbar puzzle menu.

### Load a Firefox ZIP build

1. Download the Firefox ZIP from the product page. For temporary testing you can use `about:debugging#/runtime/this-firefox` and **Load Temporary Add-on** with the `manifest.json` inside the ZIP.
2. For a persistent Firefox install, the packaged Firefox build uses a gecko ID and is intended for AMO distribution; permanent installs need a signed build.

## Install locations and local data

- All extension settings and working data stay in `chrome.storage.local` or `browser.storage.local` inside the extension's browser profile.
- Removing an extension clears its local storage. TabVault and other export-capable tools let you export a JSON/CSV backup before removal.
- Paid licenses are verified through `https://income.146-59-68-85.nip.io/licenses/verify`; restore on another browser with the checkout email. See [licensing.md](https://raw.githubusercontent.com/benthepythondev00/chrome-extensions-llms/main/licensing.md).
- Support and privacy links per extension are in [permissions-privacy.md](https://raw.githubusercontent.com/benthepythondev00/chrome-extensions-llms/main/permissions-privacy.md).

## All Extensions Pro Bundle

After installing any bundle-eligible extension, open its Pro/Upgrade screen and choose the All Extensions Pro Bundle option, or use the Stripe link:

https://buy.stripe.com/4gMcN751q6419SKdeM9AA0z

The bundle covers LeadSnap, QuickSave, TabVault, FocusGuard, ClipLead MV3, TableExport Pro, ContrastRail A11y, CompGrid Rentals, and MarginLens for Storefronts. It does not cover TableDrop or QuickCurrency Pro (billed separately through ExtensionPay); Guise is free.
