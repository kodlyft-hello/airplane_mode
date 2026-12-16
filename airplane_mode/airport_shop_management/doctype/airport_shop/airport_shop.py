# Copyright (c) 2026, Ali Raza and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import today


class AirportShop(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		airport: DF.Link
		area: DF.Float
		published: DF.Check
		shop_name: DF.Data
		shop_number: DF.Data
		shop_type: DF.Link | None
		status: DF.Literal["Available", "Occupied"]
	# end: auto-generated types

	def validate(self):
		self.status = get_shop_status(self.name)

	def on_update(self):
		update_airport_shop_counts(self.airport)
		previous = self.get_doc_before_save()
		if previous and previous.airport != self.airport:
			update_airport_shop_counts(previous.airport)

	def after_delete(self):
		update_airport_shop_counts(self.airport)


def get_shop_status(shop):
	active = frappe.db.exists(
		"Shop Contract",
		{"shop": shop, "docstatus": 1, "start_date": ["<=", today()], "end_date": [">=", today()]},
	)
	return "Occupied" if active else "Available"


def update_shop_status(shop):
	status = get_shop_status(shop)
	if frappe.db.get_value("Airport Shop", shop, "status") != status:
		frappe.db.set_value("Airport Shop", shop, "status", status)
	update_airport_shop_counts(frappe.db.get_value("Airport Shop", shop, "airport"))


def refresh_shop_statuses():
	for shop in frappe.get_all("Airport Shop", pluck="name"):
		update_shop_status(shop)


def update_airport_shop_counts(airport):
	if not airport or not frappe.db.exists("Airport", airport):
		return
	total = frappe.db.count("Airport Shop", {"airport": airport})
	occupied = frappe.db.count("Airport Shop", {"airport": airport, "status": "Occupied"})
	frappe.db.set_value(
		"Airport",
		airport,
		{"total_shops": total, "occupied_shops": occupied, "available_shops": total - occupied},
		update_modified=False,
	)
