"""Offline unit tests for the Chrome Extension Suite llms.txt and Markdown twins bundle."""
from __future__ import annotations

import json
import pathlib
import sys
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import verify  # noqa: E402


class TestChromeExtensionSuiteBundle(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.catalog = json.loads((REPO_ROOT / "catalog.json").read_text(encoding="utf-8"))
        cls.llms_txt = (REPO_ROOT / "llms.txt").read_text(encoding="utf-8")
        cls.llms_full = (REPO_ROOT / "llms-full.txt").read_text(encoding="utf-8")

    def test_offline_checks_pass(self) -> None:
        errors = verify.check_offline()
        self.assertEqual(errors, [], f"Offline checks failed: {errors}")

    def test_extension_inventory_and_required_fields(self) -> None:
        slugs = [ext["slug"] for ext in self.catalog["extensions"]]
        self.assertEqual(len(slugs), 12)
        self.assertEqual(sorted(slugs), sorted(verify.EXPECTED_EXTENSION_SLUGS))
        for ext in self.catalog["extensions"]:
            self.assertTrue(ext["features"], f"{ext['slug']} has no features")
            self.assertTrue(ext["installs"], f"{ext['slug']} has no installs")
            self.assertTrue(ext["privacyUrl"].startswith("https://listingrail.com/privacy/?ext="))
            self.assertTrue(ext["licenseVerify"]["productSlugs"] or ext["slug"] in ("guise", "quickcurrency"))

    def test_license_and_bundle_contract(self) -> None:
        suite = self.catalog["suite"]
        self.assertEqual(suite["bundle"]["priceUsd"], 49)
        self.assertEqual(suite["bundle"]["url"], "https://buy.stripe.com/4gMcN751q6419SKdeM9AA0z")
        self.assertEqual(suite["licenseVerify"]["url"], "https://income.146-59-68-85.nip.io/licenses/verify")
        self.assertIn("all_extensions", suite["licenseVerify"]["notes"])
        self.assertNotIn("tabledrop", suite["bundle"]["acceptedByLicenseProducts"])
        self.assertNotIn("quickcurrency", suite["bundle"]["acceptedByLicenseProducts"])

    def test_tabledrop_checkout_is_marked_not_live(self) -> None:
        tabledrop = next(ext for ext in self.catalog["extensions"] if ext["slug"] == "tabledrop")
        pro = tabledrop["pro"]
        self.assertIsNone(pro["monthlyUrl"])
        self.assertIsNone(pro["lifetimeUrl"])
        for plan in pro["extraPlans"]:
            self.assertIsNone(plan["checkoutUrl"])
        self.assertIn("disabled", pro["notes"].lower())

    def test_llms_full_matches_render(self) -> None:
        self.assertEqual(self.llms_full, verify.render_full(self.catalog))

    def test_llms_txt_links_all_twins(self) -> None:
        for twin in verify.EXPECTED_TWINS:
            self.assertIn(verify.raw_url(twin, self.catalog), self.llms_txt)
        self.assertIn(self.catalog["urls"]["allExtensionsBundle"], self.llms_txt)
        self.assertIn(self.catalog["urls"]["catalogJson"], self.llms_txt)

    def test_no_private_or_test_checkout_links(self) -> None:
        urls = verify.collect_urls(self.catalog)
        for url in urls:
            self.assertNotIn("buy.stripe.com/test", url)
            self.assertNotIn("testlink", url)
            self.assertTrue(url.startswith("https://"), url)


if __name__ == "__main__":
    unittest.main()
