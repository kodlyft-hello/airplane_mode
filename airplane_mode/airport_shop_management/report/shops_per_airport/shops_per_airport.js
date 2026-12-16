// Copyright (c) 2026, Ali Raza and contributors
// For license information, please see license.txt

frappe.query_reports["Shops Per Airport"] = {
	filters: [
		{
			fieldname: "airport",
			label: __("Airport"),
			fieldtype: "Link",
			options: "Airport",
		},
	],
};
