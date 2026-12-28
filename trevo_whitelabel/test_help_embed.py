from unittest.mock import patch

import frappe
from frappe.tests import IntegrationTestCase

from trevo_whitelabel.help_embed import get_help_src


def _src(conf, lang=None):
	with patch.dict(frappe.conf, conf, clear=False):
		return get_help_src(lang)


class TestHelpEmbed(IntegrationTestCase):
	def test_default_is_the_trevo_help_centre(self):
		self.assertEqual(_src({"trevo_help_url": "", "trevo_help_key": ""}), "https://trevocloud.com/help")

	def test_nepali(self):
		self.assertTrue(_src({"trevo_help_url": "", "trevo_help_key": ""}, "ne").endswith("?lang=ne"))

	def test_key_is_added_when_configured(self):
		self.assertIn("key=abc", _src({"trevo_help_url": "", "trevo_help_key": "abc"}))

	def test_only_https_is_framed(self):
		self.assertIsNone(_src({"trevo_help_url": "http://x.example/help"}))
		self.assertIsNone(_src({"trevo_help_url": "http://localhost.evil.example/help"}))
		self.assertIsNone(_src({"trevo_help_url": "javascript:alert(1)"}))

	def test_http_is_allowed_for_localhost_only(self):
		self.assertEqual(_src({"trevo_help_url": "http://localhost:3000/help", "trevo_help_key": ""}), "http://localhost:3000/help")
