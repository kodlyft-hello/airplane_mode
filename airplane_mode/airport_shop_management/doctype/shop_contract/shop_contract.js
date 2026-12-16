// Copyright (c) 2026, Ali Raza and contributors
// For license information, please see license.txt

frappe.ui.form.on("Shop Contract", {
	async onload(frm) {
		if (frm.is_new() && !frm.doc.rent_amount) {
			const amount = await frappe.db.get_single_value(
				"Airport Shop Settings",
				"default_rent_amount"
			);
			if (amount) frm.set_value("rent_amount", amount);
		}
	},
	refresh(frm) {
		if (frm.doc.docstatus === 1) {
			frm.add_custom_button(__("Collect Rent"), () => {
				frappe.new_doc("Shop Rent Payment", { contract: frm.doc.name });
			});
		}
	},
});
