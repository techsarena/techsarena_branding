# Copyright (c) 2026, Techs Arena and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class TechsarenaBrandingSettings(Document):
	def on_update(self):
		# Re-apply white-label whenever the settings are saved.
		from techsarena_branding.branding import apply_branding

		apply_branding()
