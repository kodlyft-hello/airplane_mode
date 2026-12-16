// Copyright (c) 2026, Ali Raza and contributors
// For license information, please see license.txt

frappe.ui.form.on("Airport Shop", {
	setup(frm) {
		frm.set_query("shop_type", () => ({ filters: { enabled: 1 } }));
	},
	refresh(frm) {
		if (!frm.is_new() && frm.doc.status === "Available") {
			frm.add_custom_button(__("New Contract"), () => {
				frappe.new_doc("Shop Contract", { shop: frm.doc.name });
			});
		}
	},
});
