import frappe

def execute():
    try:
        user = frappe.session.user
        if user == "Guest":
            user = "Administrator" # Fallback for testing
        
        print(f"Testing for user: {user}")
        
        friends = frappe.get_list(
            "Friend Mapping",
            filters={"a": user},
            fields=["b.full_name as full_name", "b.user_image as user_image"]
        )
        print(f"Friends found: {len(friends)}")
        for f in friends:
            print(f)
            
        # Check standard fetch
        if friends:
            friend_user = friends[0].get('b')
            # Fetch directly from User to compare
            if friend_user:
                u = frappe.get_doc("User", friend_user)
                print(f"Direct User fetch - Image: {u.user_image}")

    except Exception as e:
        print("Error:", e)
        import playback
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    pass
