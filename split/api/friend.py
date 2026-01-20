import frappe

@frappe.whitelist()
def get_friends():
    try:
        # Fetch linked friend IDs
        friends_list = frappe.get_list(
            "Friend Mapping",
            filters={"a": frappe.session.user},
            fields=["b"], # 'b' is the linked User ID
            pluck="b"     # Directly get a list of IDs
        )

        if not friends_list:
            return []

        # Fetch detailed info for those users
        return frappe.get_all(
            "User",
            filters={"name": ["in", friends_list]},
            fields=["*"]
        )

    except Exception:
        frappe.log_error(frappe.get_traceback(), "get_friends API Error")
        return []
