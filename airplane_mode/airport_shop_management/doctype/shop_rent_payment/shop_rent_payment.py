# Copyright (c) 2026, Ali Raza and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import formatdate, get_first_day, get_last_day, getdate


class ShopRentPayment(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		amended_from: DF.Link | None
		amount: DF.Currency
		contract: DF.Link
		mode_of_payment: DF.Literal["Cash", "Bank Transfer", "Card", "Cheque"]
		payment_date: DF.Date
		rent_month: DF.Date
		shop: DF.Link | None
		tenant: DF.Link | None
	# end: auto-generated types

	def validate(self):
		self.rent_month = get_first_day(self.rent_month)
		contract = frappe.db.get_value(
			"Shop Contract", self.contract, ["docstatus", "start_date", "end_date"], as_dict=True
		)
		if contract.docstatus != 1:
			frappe.throw(f"Contract {self.contract} must be submitted before collecting rent.")
		if not (
			get_first_day(contract.start_date) <= getdate(self.rent_month) <= get_last_day(contract.end_date)
		):
			frappe.throw(
				f"{formatdate(self.rent_month, 'MMMM yyyy')} is outside contract {self.contract}'s period."
			)
		duplicate = frappe.db.exists(
			"Shop Rent Payment",
			{
				"contract": self.contract,
				"rent_month": self.rent_month,
				"docstatus": 1,
				"name": ["!=", self.name],
			},
		)
		if duplicate:
			frappe.throw(
				f"Rent for {formatdate(self.rent_month, 'MMMM yyyy')} is already collected in {duplicate}."
			)
