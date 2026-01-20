import frappe

@frappe.whitelist()
def get_summary_for_session_user():
	  user = frappe.session.user
	  return get_summary_for_user(user)
	
def get_summary_for_user(user:str) -> list:
	
	owes_to_user = frappe.get_all("Split Ledger Entry",fields=[{'SUM':"amount",'as':'amount'},"currency","credit_user"],filters={"debit_user":user},group_by='credit_user')
	owed_to_user_dict = {}
	for record in owes_to_user:
		 owed_to_user_dict[record['credit_user']]  = {
			 'amount' : record['amount'],
			 'currency':record['currency']
		 }
	
			 

	user_owes =  frappe.get_all("Split Ledger Entry",fields=[{'SUM':"amount",'as':'amount'},"currency","debit_user"],filters={"credit_user":user},group_by='debit_user')
	
	user_owes_dict = {}
	for record in user_owes:
		 user_owes_dict[record['debit_user']]  = {
			 'amount' : record['amount'],
			 'currency':record['currency']
		 }
	unique_friends = set(list(owed_to_user_dict.keys())).union(set(list(user_owes_dict.keys())))
	summary = {}

	for friend in unique_friends:

		owed = owed_to_user_dict.get(friend, {}).get("amount", 0)
		owes = user_owes_dict.get(friend, {}).get("amount", 0)

		net = owed - owes
		
		if net > 0:
			summary[friend] = {
				"net_amount": net,
				"type": "to_receive"
			}

		elif net < 0:
			summary[friend] = {
				"net_amount": abs(net),
				"type": "to_send"
			}

		else:
			summary[friend] = {
				"net_amount": 0,
				"type": "even"
			}

	for friend in summary:
		summary[friend]['full_name'] = frappe.db.get_value('User',{'name':friend},"full_name")

	return summary


	# summary = {}
  
	
