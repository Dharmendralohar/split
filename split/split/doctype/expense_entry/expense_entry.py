# Copyright (c) 2026, Dharmendra and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class ExpenseEntry(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF
		from split.split.doctype.expense_split.expense_split import ExpenseSplit

		amended_from: DF.Link | None
		amount: DF.Currency
		currency: DF.Link
		date: DF.Date | None
		description: DF.SmallText | None
		notes: DF.SmallText | None
		paid: DF.Link | None
		split: DF.Table[ExpenseSplit]
		split_method: DF.Literal["Equally", "Manual"]
	# end: auto-generated types

	def validate(self):
		self.apply_split()
	 
	def apply_split(self):
		if self.split_method == "Equally":
			self.calculate_equal_splits()
		else:
			pass
		
		
	def calculate_equal_splits(self):
		num_splits = int(len(self.split))
		amount = float(self.amount)
		split_amount = amount / num_splits

		for s in self.split:
			s.amount = split_amount
	def on_submit(self):
		self.create_ledger_entries()
	def create_ledger_entries(self):
		for split in self.split:
			if split.user == self.paid:
		# frappe.throw(':::::::')
				continue
			le = frappe.new_doc("Split Ledger Entry")
			le.amount= split.amount
			le.currency = split.currency
			le.credit_user = split.user
			le.debit_user = self.paid
			le.expense = self.name
			le.insert().submit()