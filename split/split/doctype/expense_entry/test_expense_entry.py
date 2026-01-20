# Copyright (c) 2026, Dharmendra and Contributors
# See license.txt

# import frappe
from frappe.tests import IntegrationTestCase


# On IntegrationTestCase, the doctype test records and all
# link-field test record dependencies are recursively loaded
# Use these module variables to add/remove to/from that list
EXTRA_TEST_RECORD_DEPENDENCIES = []  # eg. ["User"]
IGNORE_TEST_RECORD_DEPENDENCIES = []  # eg. ["User"]



class IntegrationTestExpenseEntry(IntegrationTestCase):
	"""
	Integration tests for ExpenseEntry.
	Use this class for testing interactions between multiple components.
	"""
	def test_equal_split_calculation(self):
		test_expense = frappe.get_doc({
			'doctype':'Expense',
			'paid_by': "riya@gmail.com"
		}).insert()