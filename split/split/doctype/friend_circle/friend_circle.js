// Copyright (c) 2026, Dharmendra and contributors
// For license information, please see license.txt

frappe.ui.form.on("Friend Circle", {
	refresh(frm) {
        frm.set_query('user',function(){
          return {
            filters:{
             ignore_user_type : true  
            }
          }  
        })
	},
});

frappe.ui.form.on("User Friendss", {
	refresh(frm) {
        
	},
});