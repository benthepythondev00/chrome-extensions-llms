"""Offline consistency checks and live URL verification for the Chrome Extension Suite docs."""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG_PATH = ROOT / "catalog.json"
LLMS_PATH = ROOT / "llms.txt"
LLMS_FULL_PATH = ROOT / "llms-full.txt"
README_PATH = ROOT / "README.md"

EXPECTED_EXTENSION_SLUGS = (
    "leadsnap",
    "quicksave",
    "tabvault",
    "focusguard",
    "quickcurrency",
    "crm-email-clipper-mv3",
    "guise",
    "tabledrop",
    "table-csv-exporter-pro",
    "accessibility-contrast-audit",
    "rental-comp-sheet-exporter",
    "shopify-margin-inspector",
)

EXPECTED_TWINS = (
    "overview.md",
    "extensions.md",
    "pricing.md",
    "licensing.md",
    "install.md",
    "permissions-privacy.md",
    "workflows.md",
    "faq.md",
)

ALLOWED_HOSTS = {
    "github.com",
    "raw.githubusercontent.com",
    "chromewebstore.google.com",
    "addons.mozilla.org",
    "listingrail.com",
    "buy.stripe.com",
    "income.146-59-68-85.nip.io",
    "benthepythondev00.github.io",
}

FORBIDDEN_TOKENS = (
    "sk_live_",
    "rk_live_",
    "whsec_",
    "AIza",
    "ghp_",
    "xoxb-",
    "BEGIN PRIVATE KEY",
)


def load_catalog() -> dict:
    return json.loads(CATALOG_PATH.read_text(encoding="utf-8"))


def raw_url(filename: str, catalog: dict) -> str:
    return f"{catalog['urls']['rawBase']}/{filename}"


def render_full(catalog: dict) -> str:
    parts = [
        "# Chrome Extension Suite: Complete Reference",
        "",
        f"Source repository: {catalog['urls']['repository']}",
        f"Generated from catalog.json snapshot dated {catalog['generatedAt']}",
        "",
    ]
    for filename in catalog["twins"]:
        body = (ROOT / filename).read_text(encoding="utf-8").strip()
        parts.append("---")
        parts.append(f"Source: {raw_url(filename, catalog)}")
        parts.append("")
        parts.append(body)
        parts.append("")
    return "\n".join(parts).rstrip() + "\n"


def collect_urls(catalog: dict) -> list[str]:
    urls: set[str] = {catalog["urls"]["repository"], catalog["urls"]["allExtensionsBundle"], catalog["urls"]["licenseVerify"]}
    for ext in catalog["extensions"]:
        for install in ext.get("installs", []):
            if install.get("url"):
                urls.add(install["url"])
        for key in ("landingUrl", "supportUrl", "privacyUrl"):
            if ext.get(key):
                urls.add(ext[key])
        pro = ext.get("pro") or {}
        for key in ("monthlyUrl", "lifetimeUrl"):
            if pro.get(key):
                urls.add(pro[key])
        for plan in pro.get("extraPlans", []) or []:
            if plan.get("checkoutUrl"):
                urls.add(plan["checkoutUrl"])
    for url in list(urls):
        host = re.sub(r"^https?://", "", url).split("/")[0]
        if host not in ALLOWED_HOSTS:
            raise ValueError(f"Unexpected external host in catalog: {host} ({url})")
    return sorted(urls)


def check_offline() -> list[str]:
    errors: list[str] = []
    catalog = load_catalog()

    if len(catalog.get("extensions", [])) != 12:
        errors.append(f"Expected 12 extensions, found {len(catalog.get('extensions', []))}")
    slugs = tuple(ext.get("slug") for ext in catalog.get("extensions", []))
    if sorted(slugs) != sorted(EXPECTED_EXTENSION_SLUGS):
        errors.append(f"Extension slugs mismatch: {slugs}")
    if len(set(slugs)) != len(slugs):
        errors.append("Duplicate extension slugs in catalog.json")
    if tuple(catalog.get("twins", [])) != EXPECTED_TWINS:
        errors.append(f"Twin list mismatch: {catalog.get('twins')}")

    for ext in catalog["extensions"]:
        for field in ("folder", "name", "shortName", "category", "summary", "description", "free", "licenseVerify", "installs", "privacyUrl"):
            if field not in ext or ext[field] in (None, "", []):
                if field in ("free",) and ext.get("pro") is None:
                    continue
                if field in ("installs",):
                    errors.append(f"{ext.get('slug')}: no install URLs")
                elif field not in ext:
                    errors.append(f"{ext.get('slug')}: missing {field}")
        if not ext.get("installs"):
            errors.append(f"{ext.get('slug')}: installs list is empty")
        for install in ext.get("installs", []):
            if not str(install.get("url", "")).startswith("https://"):
                errors.append(f"{ext.get('slug')}: install URL must be https")
        if not str(ext.get("privacyUrl", "")).startswith("https://listingrail.com/privacy/"):
            errors.append(f"{ext.get('slug')}: unexpected privacy URL {ext.get('privacyUrl')}")
        perms = ext.get("permissions", [])
        if not perms:
            errors.append(f"{ext.get('slug')}: no permissions documented")
        for perm in perms:
            if not perm.get("name") or not perm.get("why"):
                errors.append(f"{ext.get('slug')}: permission entry missing name/why")

    llms_txt = LLMS_PATH.read_text(encoding="utf-8")
    if not llms_txt.startswith("# "):
        errors.append("llms.txt must start with an H1")
    if "\n> " not in llms_txt:
        errors.append("llms.txt must contain a blockquote summary")
    for twin in EXPECTED_TWINS:
        if raw_url(twin, catalog) not in llms_txt:
            errors.append(f"llms.txt missing raw URL for {twin}")
        path = ROOT / twin
        if not path.is_file():
            errors.append(f"Missing twin file: {twin}")
        elif len(path.read_text(encoding="utf-8").strip()) < 300:
            errors.append(f"Twin too short: {twin}")

    expected_full = render_full(catalog)
    if not LLMS_FULL_PATH.is_file():
        errors.append("Missing llms-full.txt")
    elif LLMS_FULL_PATH.read_text(encoding="utf-8") != expected_full:
        errors.append("llms-full.txt differs from deterministic render of twins")

    readme = README_PATH.read_text(encoding="utf-8")
    for token in ("llms.txt", "catalog.json", "licensing.md", "pricing.md", "All Extensions Pro Bundle"):
        if token not in readme:
            errors.append(f"README.md missing expected content: {token}")

    docs_text = "\n".join(
        [llms_txt, readme]
        + [(ROOT / twin).read_text(encoding="utf-8") for twin in EXPECTED_TWINS]
    )
    for token in FORBIDDEN_TOKENS:
        if token in docs_text:
            errors.append(f"Forbidden secret-like token found in docs: {token}")

    # Every extension name should be discoverable in the main reference and llms index.
    for ext in catalog["extensions"]:
        if ext["shortName"] not in llms_txt and ext["name"] not in llms_txt:
            errors.append(f"llms.txt missing product: {ext['shortName']}")
        if ext["shortName"] not in (ROOT / "extensions.md").read_text(encoding="utf-8"):
            errors.append(f"extensions.md missing product: {ext['shortName']}")

    # Key price checks against the catalog to catch copy drift in docs.
    pricing_md = (ROOT / "pricing.md").read_text(encoding="utf-8")
    for needle in ("$4.99/month", "$3.99/month", "$2.99/month", "$1.99/month", "$0.99/month", "$29.99 once", "$49 one-time", "all_extensions", "TableDrop"):
        if needle not in pricing_md:
            errors.append(f"pricing.md missing expected fact: {needle}")

    # Confirm no GitHub Pages landings for retired assets are referenced except TableDrop and QuickSave.
    for twin in EXPECTED_TWINS + ("llms.txt", "README.md"):
        text = (ROOT / twin).read_text(encoding="utf-8")
        for match in re.findall(r"https://benthepythondev00\.github\.io/[A-Za-z0-9/_-]+", text):
            if not (match.startswith("https://benthepythondev00.github.io/tabledrop-extension") or match.startswith("https://benthepythondev00.github.io/quicksave-extension")):
                errors.append(f"Unexpected github.io URL in {twin}: {match}")

    return errors


def fetch_status(url: str, timeout: int = 30) -> tuple[int, str]:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "chrome-extensions-llms-verify/1.0 (Mozilla/5.0)",
            "X-IE-Probe": "1",
            "Accept": "*/*",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, resp.geturl()
    except urllib.error.HTTPError as exc:
        return exc.code, url


def verify_links() -> list[str]:
    errors: list[str] = []
    catalog = load_catalog()
    for url in collect_urls(catalog):
        if url == catalog["urls"]["repository"]:
            continue
        try:
            status, final = fetch_status(url)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{url}: {type(exc).__name__}: {exc}")
            continue
        if status != 200:
            errors.append(f"{url}: HTTP {status} (final {final})")

    # Verify license API contract for a bogus key returns JSON active:false.
    probe = f"{catalog['urls']['licenseVerify']}?product=tableexport&key=probe-not-real"
    try:
        req = urllib.request.Request(
            probe,
            headers={"User-Agent": "chrome-extensions-llms-verify/1.0", "X-IE-Probe": "1"},
        )
        with urllib.request.urlopen(req, timeout=30) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
            if resp.status != 200 or payload != {"active": False}:
                errors.append(f"License verify probe unexpected response: HTTP {resp.status} {payload}")
    except Exception as exc:  # noqa: BLE001
        errors.append(f"License verify probe failed: {type(exc).__name__}: {exc}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Run offline consistency checks")
    parser.add_argument("--verify-links", action="store_true", help="Probe every external URL (network)")
    parser.add_argument("--write-full", action="store_true", help="Rebuild llms-full.txt from twins")
    args = parser.parse_args()
    catalog = load_catalog()

    if args.write_full:
        LLMS_FULL_PATH.write_text(render_full(catalog), encoding="utf-8")
        print("Wrote llms-full.txt")

    if args.check or not (args.verify_links or args.write_full):
        errors = check_offline()
        if errors:
            for err in errors:
                print("ERROR:", err, file=sys.stderr)
            return 1
        print(f"Offline checks passed ({len(catalog['extensions'])} extensions, {len(catalog['twins'])} twins).")

    if args.verify_links:
        errors = verify_links()
        if errors:
            for err in errors:
                print("ERROR:", err, file=sys.stderr)
            return 1
        print(f"Live link verification passed ({len(collect_urls(catalog)) - 1} URLs + license API probe).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
