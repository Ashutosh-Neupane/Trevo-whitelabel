import frappe
from frappe import _

from trevo_whitelabel.help_embed import get_help_src

no_cache = 1
sitemap = 0


def get_context(context):
	"""Signed-in clients see their own Help Centre; guests sign in first and come back."""
	if frappe.session.user == "Guest":
		frappe.local.flags.redirect_location = "/login?redirect-to=/help"
		raise frappe.Redirect

	context.no_header = 1
	context.no_footer = 1
	context.title = _("Help")
	context.help_src = get_help_src(frappe.form_dict.get("lang"))
	context.metatags = {"robots": "noindex, nofollow"}
	return context
