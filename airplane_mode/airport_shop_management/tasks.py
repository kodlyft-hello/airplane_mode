import frappe
from frappe.utils import fmt_money, formatdate, get_first_day, get_last_day, today


def send_rent_reminders():
	if not frappe.db.get_single_value("Airport Shop Settings", "enable_rent_reminders"):
		return
	month = get_first_day(today())
	contracts = frappe.get_all(
		"Shop Contract",
		filters={"docstatus": 1, "start_date": ["<=", get_last_day(month)], "end_date": [">=", month]},
		fields=["name", "shop", "tenant", "rent_amount"],
	)
	for contract in contracts:
		if frappe.db.exists(
			"Shop Rent Payment", {"contract": contract.name, "rent_month": month, "docstatus": 1}
		):
			continue
		tenant = frappe.db.get_value("Tenant", contract.tenant, ["tenant_name", "email"], as_dict=True)
		if not tenant.email:
			continue
		shop = frappe.db.get_value(
			"Airport Shop", contract.shop, ["shop_name", "shop_number", "airport"], as_dict=True
		)
		frappe.sendmail(
			recipients=[tenant.email],
			subject=f"Rent due for {formatdate(month, 'MMMM yyyy')}: {shop.shop_name}",
			template="rent_reminder",
			args={
				"tenant": tenant,
				"shop": shop,
				"month": formatdate(month, "MMMM yyyy"),
				"due_by": formatdate(get_last_day(month)),
				"amount": fmt_money(contract.rent_amount, currency=frappe.db.get_default("currency")),
			},
			reference_doctype="Shop Contract",
			reference_name=contract.name,
		)
