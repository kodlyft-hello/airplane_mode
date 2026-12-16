# Copyright (c) 2026, Ali Raza and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

from airplane_mode.airport_shop_management.doctype.airport_shop.airport_shop import update_shop_status


class ShopContract(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		amended_from: DF.Link | None
		end_date: DF.Date
		rent_amount: DF.Currency
		shop: DF.Link
		start_date: DF.Date
		tenant: DF.Link
	# end: auto-generated types

	def before_validate(self):
		if not self.rent_amount:
			self.rent_amount = frappe.db.get_single_value("Airport Shop Settings", "default_rent_amount") or 0

	def validate(self):
		if self.end_date < self.start_date:
			frappe.throw("Expiry Date cannot be before Start Date.")
		overlap = frappe.db.exists(
			"Shop Contract",
			{
				"shop": self.shop,
				"docstatus": 1,
				"name": ["!=", self.name],
				"start_date": ["<=", self.end_date],
				"end_date": [">=", self.start_date],
			},
		)
		if overlap:
			frappe.throw(f"Shop {self.shop} is already leased for these dates under {overlap}.")

	def on_submit(self):
		update_shop_status(self.shop)

	def on_cancel(self):
		update_shop_status(self.shop)
