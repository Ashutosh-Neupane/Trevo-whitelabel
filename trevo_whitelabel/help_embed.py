"""The /help page of a Trevo site: the signed-in client's own Help Centre, in an iframe.

The Help Centre (trevocloud.com/help) decides what to show from the website that frames it:
each client's site address is registered once in the CMS (Help customer > websites), and
the Help Centre then shows that client's manual with no key in the link. So this page only
frames the Help Centre; it never decides or exposes who the client is.

Site config (all optional):
  trevo_help_url   the Help Centre to frame (default https://trevocloud.com/help). https only,
                   except plain http for localhost, so it can be tried on a developer machine.
  trevo_help_key   the client's access key, for a site address not registered in the CMS.
                   It goes in the iframe address, so prefer registering the site.
"""

from urllib.parse import urlencode, urlparse

import frappe

DEFAULT_HELP_URL = "https://trevocloud.com/help"


def _is_allowed_scheme(parts):
	if parts.scheme == "https":
		return True
	host = parts.hostname or ""
	return parts.scheme == "http" and (host == "localhost" or host.endswith(".localhost"))


def get_help_src(lang=None):
	"""The iframe address, or None when the configured address is not a safe https URL."""
	base = frappe.conf.get("trevo_help_url") or DEFAULT_HELP_URL
	parts = urlparse(base)
	if not parts.netloc or not _is_allowed_scheme(parts):
		return None

	params = {}
	if lang == "ne":
		params["lang"] = "ne"
	key = (frappe.conf.get("trevo_help_key") or "").strip()
	if key:
		params["key"] = key

	return base + ("?" + urlencode(params) if params else "")
