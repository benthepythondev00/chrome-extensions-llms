# Pricing and Checkout Links

Every extension in the benthepythondev0 Chrome Extension Suite has a free tier that needs no account. Pro upgrades are sold through Stripe payment links on `buy.stripe.com` except QuickCurrency, which uses ExtensionPay. The All Extensions Pro Bundle costs $49 one-time and unlocks Pro in every extension that verifies against the shared license service.

Last updated: 2026-12-16

## Price table

| Extension | Free tier | Monthly Pro | Lifetime Pro | All Extensions Bundle eligible | Checkout link(s) |
| --- | --- | --- | --- | --- | --- |
| LeadSnap | 25 leads after a 7-day trial | $4.99/month | $9 once | Yes | [Monthly](https://buy.stripe.com/9B66oJ2Ti2RP3umeiQ9AA08) · [Lifetime](https://buy.stripe.com/fZueVf2TieAx3um2A89AA09) |
| QuickSave | 10 clips, 5 snippets | $3.99/month | $24 once | Yes | [Monthly](https://buy.stripe.com/eVq9AV9hG8c91me3Ec9AA0a) · [Lifetime](https://buy.stripe.com/bJe5kFbpOdwt9SK4Ig9AA0b) |
| TabVault | 5 named sessions, unlimited autosaves | $2.99/month | $29 once | Yes | [Monthly](https://buy.stripe.com/28E7sN1Pe1NL1me5Mk9AA0G) · [Lifetime](https://buy.stripe.com/aFa14p1Pe8c9aWO4Ig9AA0x) |
| FocusGuard | 8 sessions/day | $1.99/month | $29.99 once | Yes | [Monthly](https://buy.stripe.com/aFadRb2Ti0JH4yqdeM9AA0u) · [Lifetime](https://buy.stripe.com/3cIcN73Xm1NL2qi5Mk9AA0v) |
| QuickCurrency | 10 price-log checks | $0.99/month via ExtensionPay | $9.99 once via ExtensionPay | No | Purchased in extension via ExtensionPay |
| ClipLead MV3 | 25 saved contacts | $9/month | Included in bundle | Yes | [Monthly](https://buy.stripe.com/eVq7sNdxW9gd0iaa2A9AA0J) |
| Guise | All features free | Free | Free | Not applicable | None |
| TableDrop | 250 exported rows/month, unlimited preview | Listed: Pro $9/month (10,000 rows), Agency $29/month (100,000 rows); checkout URLs not wired in current source | Listed: $9 one-time 3,000-row pack; checkout URLs not wired in current source | No | None active; buy buttons disabled in current build |
| TableExport Pro | 100 rows single-page CSV/TSV | $9/month | Included in bundle | Yes | [Monthly](https://buy.stripe.com/9B63cx0La1NL4yq5Mk9AA0H) |
| ContrastRail A11y | Unlimited AA scans, 25 exported issues/page | $9/month | Included in bundle | Yes | [Monthly](https://buy.stripe.com/aFa7sN9hG8c96GyfmU9AA13) |
| CompGrid Rentals | 25 comps/page | $9/month | Included in bundle | Yes | [Monthly](https://buy.stripe.com/9B6fZj8dC8c92qi8Yw9AA0Z) |
| MarginLens for Storefronts | 3 snapshots, 25 SKUs CSV, top 5 apps | $9/month | Included in bundle | Yes | [Monthly](https://buy.stripe.com/28E00l2TieAxaWOb6E9AA0I) |

## All Extensions Pro Bundle

- **Price:** $49 one-time (Stripe payment link `https://buy.stripe.com/4gMcN751q6419SKdeM9AA0z`).
- **What it unlocks:** Pro in LeadSnap, QuickSave, TabVault, FocusGuard, ClipLead MV3, TableExport Pro, ContrastRail A11y, CompGrid Rentals, and MarginLens for Storefronts.
- **How the bundle is recognized:** the license service stores bundle purchases under product key `all_extensions`; any extension querying `/licenses/verify` for its own product also matches an active `all_extensions` license.
- **What it does not include:** TableDrop (not registered in the shared license service catalog) and QuickCurrency Pro (billed by ExtensionPay separately).

## How checkout and restore work

1. The extension generates a random local install key (a UUID with dashes removed) and stores it in browser local storage.
2. Pro checkout opens the Stripe payment link with `?client_reference_id=<installKey>` appended.
3. Stripe sends a paid checkout webhook to the license service with the product and plan from the payment link.
4. The service stores only one-way hashes of the install key and checkout email, with the plan and active state.
5. The extension calls `GET /licenses/verify?product=<slug>&key=<installKey>` and unlocks Pro only when the answer is `{"active": true}`.
6. To restore on another browser, the user enters the checkout email and the extension sends `POST /licenses/verify` with `Content-Type: text/plain` and JSON body `{"product":"<slug>","email":"<email>"}`.

For the endpoint contract, product slugs, limits, and offline behavior, read [licensing.md](https://raw.githubusercontent.com/benthepythondev00/chrome-extensions-llms/main/licensing.md).

## Pricing notes

- Prices are charged in US dollars by Stripe on the `buy.stripe.com` links above; QuickCurrency's Pro billing is handled by ExtensionPay.
- Restoring with a checkout email works for both monthly and lifetime purchases; no account is created.
- TableDrop's published listing describes Pro, Agency, and a 3,000-row pack, but the current source defines empty checkout URLs, so no paid TableDrop checkout is live in this build.
- No extension offers a hidden trial beyond the LeadSnap 7-day trial; every other free tier is permanent.

## Attribution

Products and checkout links are maintained by benthepythondev0 / Listingrail (Ben Jonas Goedecke, Varna, Bulgaria, EU). Support: benthepythondev0@gmail.com
