# Copyright (c) 2026, Techs Arena and contributors
# For license information, please see license.txt

"""Two-tier white-label engine.

* **Client brand** (per deployment) — the login/HR name + logo shown as the main
  mark on the login page and desk navbar. Resolved with this precedence:
  ``site_config`` keys  >  Techsarena Branding Settings  >  the developer brand.
  The config keys make deploys scriptable:
  ``bench --site SITE set-config hr_login_name "Acme HR"`` and
  ``bench --site SITE set-config hr_login_logo /assets/.../acme.png``.

* **Developer credit** (fixed) — "Developed by Techs Arena" + the bundled Techs
  Arena mark, rendered in the login footer and a desk footer badge by
  ``dev_credit.js``. Values are also exposed on the boot so the desk badge can
  read them.

``apply_branding`` pushes the resolved client brand into Website Settings and
Navbar Settings (the two doctypes Frappe reads for login + navbar). Safe to run
repeatedly; called from ``after_install`` / ``after_migrate`` and on save.
"""

import frappe
from frappe.utils import cint

VENDOR_MARK = "/assets/techsarena_branding/images/techs_arena_mark.png"
DEFAULT_LOGO = "/assets/techsarena_branding/images/ta_logo.svg"


def _conf(key):
	val = frappe.conf.get(key)
	return val.strip() if isinstance(val, str) and val.strip() else None


def resolve():
	"""Return the resolved brand values (config > settings > defaults)."""
	s = None
	if frappe.db.exists("DocType", "Techsarena Branding Settings"):
		s = frappe.get_single("Techsarena Branding Settings")

	dev_name = (getattr(s, "developed_by", None) or "Techs Arena").strip()
	dev_logo = getattr(s, "developer_logo", None) or VENDOR_MARK
	show_dev = cint(getattr(s, "show_developed_by", 1)) if s else 1

	# client brand: config wins, then settings, then fall back to developer brand.
	# A single Logo cascades to every slot unless an Advanced override is set.
	client_name = _conf("hr_login_name") or (getattr(s, "brand_name", None) if s else None) or f"{dev_name} HR"
	conf_logo = _conf("hr_login_logo")
	logo = conf_logo or (getattr(s, "app_logo", None) if s else None) or VENDOR_MARK
	navbar_logo = logo
	# config logo wins over the form's login override too
	login_logo = conf_logo or (getattr(s, "login_logo", None) if s else None) or logo

	return {
		"client_name": client_name,
		"navbar_logo": navbar_logo,
		"login_logo": login_logo,
		"favicon": (getattr(s, "favicon", None) if s else None) or logo,
		"splash": (getattr(s, "splash_image", None) if s else None) or logo,
		"copyright": (getattr(s, "copyright", None) if s else None) or f"© {dev_name}",
		"hide_frappe": cint(getattr(s, "hide_frappe_footer", 1)) if s else 1,
		"dev_name": dev_name,
		"dev_logo": dev_logo,
		"show_dev": show_dev,
	}


@frappe.whitelist()
def apply_branding(*args, **kwargs):
	if not frappe.db.exists("DocType", "Techsarena Branding Settings"):
		return
	r = resolve()

	nav = frappe.get_single("Navbar Settings")
	nav.app_logo = r["navbar_logo"]
	nav.flags.ignore_permissions = True
	nav.save(ignore_permissions=True)

	ws = frappe.get_single("Website Settings")
	ws.app_name = r["client_name"]
	ws.app_logo = r["login_logo"]
	ws.banner_image = r["navbar_logo"]
	ws.brand_html = (
		f'<img src="{r["navbar_logo"]}" alt="{frappe.utils.escape_html(r["client_name"])}" '
		f'style="height:24px;margin-right:6px;vertical-align:middle">'
	)
	if r["favicon"]:
		ws.favicon = r["favicon"]
	if r["splash"]:
		ws.splash_image = r["splash"]
	ws.copyright = r["copyright"]
	if r["show_dev"]:
		ws.footer_powered = f'Developed by {r["dev_name"]}'
	if r["hide_frappe"]:
		ws.hide_footer_signup = 1
		ws.disable_signup = 1
	ws.flags.ignore_permissions = True
	ws.save(ignore_permissions=True)

	frappe.db.commit()
	frappe.clear_cache()
	return r


def boot_session(bootinfo):
	"""Expose brand + developer credit to the desk client."""
	try:
		r = resolve()
		bootinfo["app_name"] = r["client_name"]
		bootinfo["ta_dev_credit"] = {
			"show": r["show_dev"],
			"name": r["dev_name"],
			"logo": r["dev_logo"],
		}
	except Exception:
		pass
