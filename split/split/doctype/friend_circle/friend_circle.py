# Copyright (c) 2026, Dharmendra and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class FriendCircle(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF
		from split.split.doctype.user_friendss.user_friendss import UserFriendss

		table_habg: DF.Table[UserFriendss]
		user: DF.Link | None
	# end: auto-generated types

	pass
