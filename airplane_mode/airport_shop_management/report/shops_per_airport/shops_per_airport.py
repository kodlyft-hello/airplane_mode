# Copyright (c) 2026, Ali Raza and contributors
# For license information, please see license.txt

import frappe


def execute(filters=None):
	filters = filters or {}
	columns = [
		{"label": "Airport", "fieldname": "airport", "fieldtype": "Link", "options": "Airport", "width": 280},
		{"label": "Total Shops", "fieldname": "total", "fieldtype": "Int", "width": 120},
		{"label": "Occupied", "fieldname": "occupied", "fieldtype": "Int", "width": 120},
		{"label": "Available", "fieldname": "available", "fieldtype": "Int", "width": 120},
	]
	shop_filters = {"airport": filters["airport"]} if filters.get("airport") else {}
	rows = {}
	for shop in frappe.get_all("Airport Shop", filters=shop_filters, fields=["airport", "status"]):
		row = rows.setdefault(
			shop.airport, {"airport": shop.airport, "total": 0, "occupied": 0, "available": 0}
		)
		row["total"] += 1
		row["occupied" if shop.status == "Occupied" else "available"] += 1
	data = [rows[name] for name in sorted(rows)]
	chart = {
		"data": {
			"labels": [row["airport"] for row in data],
			"datasets": [
				{"name": "Occupied", "values": [row["occupied"] for row in data]},
				{"name": "Available", "values": [row["available"] for row in data]},
			],
		},
		"type": "bar",
		"barOptions": {"stacked": 1},
	}
	return columns, data, None, chart
