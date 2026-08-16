// Copyright (c) 2026, Techs Arena and contributors
// For license information, please see license.txt

frappe.ui.form.on("Techsarena Branding Settings", {
	apply_now(frm) {
		frm.save().then(() => {
			frappe.show_alert({ message: __("Branding applied. Reloading…"), indicator: "green" });
			setTimeout(() => window.location.reload(), 1200);
		});
	},
});
