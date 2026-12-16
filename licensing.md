# Licensing API and Purchase Verification

The shared Pro licensing service for the benthepythondev0 Chrome Extension Suite is a small JSON endpoint at `https://income.146-59-68-85.nip.io/licenses/verify`. It answers only whether a product has an active license for an install key or checkout email: `{"active": true|false}`.

Last updated: 2026-12-16

## Endpoint contract

### Check by install key

```http
GET /licenses/verify?product=<licenseProductSlug>&key=<installKey>
Host: income.146-59-68-85.nip.io
```

- `product` is the extension's license product slug from the table below.
- `key` is the random install key generated in the browser and stored locally. Stripe receives it as `client_reference_id` on the payment link.
- Response: `{"active": true}` or `{"active": false}`, always the same shape for unknown, inactive, and unknown-product values.

### Restore by checkout email

```http
POST /licenses/verify
Host: income.146-59-68-85.nip.io
Content-Type: text/plain

{"product":"tableexport","email":"buyer@example.com"}
```

Use `Content-Type: text/plain` with a JSON body so the request is CORS-safelisted and needs no `OPTIONS` preflight or host permission. The email is sent only in the body, never in a URL or query string.

### Response headers

- `access-control-allow-origin: *`
- `cache-control: no-store`
- `content-type: application/json`

## License product slugs

| Extension | Product slug(s) | Bundle eligible |
| --- | --- | --- |
| LeadSnap | `leadsnap` | Yes |
| QuickSave | `quicksave` | Yes |
| TabVault | `tabvault` | Yes |
| FocusGuard | `focusguard` | Yes |
| ClipLead MV3 | `clipleadmv3` | Yes |
| TableExport Pro | `tableexport` | Yes |
| ContrastRail A11y | `contrastraila11y` | Yes |
| CompGrid Rentals | `compgridrentals` | Yes |
| MarginLens for Storefronts | `marginlensforstorefronts` | Yes |
| TableDrop | `tabledrop` (Pro), `tabledrop_agency` (Agency), `tabledrop_pack` (3,000-row pack) | Pro only |
| QuickCurrency | none; uses ExtensionPay (`quickcurrency`) | No |
| Guise | none; free only | Not applicable |

## Bundle licenses

A purchase of the All Extensions Pro Bundle ($49 one-time) is stored under the license product key `all_extensions`. When an extension verifies its own product slug, the service also accepts an active license for `all_extensions`. This is how one bundle purchase unlocks Pro across LeadSnap, QuickSave, TabVault, FocusGuard, ClipLead MV3, TableExport Pro, ContrastRail A11y, CompGrid Rentals, and MarginLens for Storefronts. TableDrop is not currently in the license service catalog (so verify returns inactive for its slugs), QuickCurrency uses ExtensionPay, and Guise is free.

## Install key rules and checkout wiring

- The extension creates a random key with `crypto.randomUUID().replace(/-/g, '')` (32 hexadecimal characters) on first use and keeps it in `chrome.storage.local` (or `browser.storage.local` in Firefox).
- The service accepts keys matching `[A-Za-z0-9_-]{16,200}`.
- Stripe payment links are opened with `?client_reference_id=<encodeURIComponent(installKey)>`; the paid checkout webhook stores the license against the hashed key and checkout email.
- For the TableDrop 3,000-row pack, the extension creates a fresh key per purchase so each paid pack is credited once.
- On network failure or timeout, extensions keep their last cached Pro state rather than locking a paying user out of Pro features.
- Unlock only happens when the boolean field `active` is exactly `true`.

## Privacy and rate limits of the license service

- The service stores one-way hashes of the install key and checkout email with the plan and active state. It never stores the raw key or email, and it never receives page content, scraped data, or exported files.
- Per-IP limits are 30 key lookups per 60 seconds and 5 email lookups per 600 seconds.
- Example live probe (invalid key, no license created):

```bash
curl -s "https://income.146-59-68-85.nip.io/licenses/verify?product=tableexport&key=not-a-real-key"
# {"active":false}
```

## Code reference

Each extension keeps the client logic in its own source folder:

- WXT extensions (LeadSnap, QuickSave, TabVault, FocusGuard, TableDrop): `src/lib/payment.ts` or `src/lib/license.ts`.
- Static MV3 extensions (ClipLead, TableExport Pro, ContrastRail A11y, CompGrid Rentals, MarginLens): `lib/license.js`.

Every client builds the same request pair: `GET` for install-key checks and `POST` with `text/plain` for email restore. The shared service lives behind `https://income.146-59-68-85.nip.io/licenses/verify`, and all checkout links point to official Stripe payment pages under `https://buy.stripe.com/` (QuickCurrency uses ExtensionPay instead).
