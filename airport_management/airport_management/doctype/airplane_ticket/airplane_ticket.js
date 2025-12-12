// Copyright (c) 2025, Yash Prajapati and contributors
// For license information, please see license.txt

frappe.ui.form.on("Airplane Ticket", {
	refresh(frm) {
        frm.add_custom_button(__("Assign Seat"), function() {
// perform desired action such as routing to new form or fetching etc.
let d = new frappe.ui.Dialog({
    title: 'Select Seat',
    fields: [
        {
            label: 'Seat Number',
            fieldname: 'Seat',
            fieldtype: 'Data'
        }
    ],
    size: 'small', // small, large, extra-large 
    primary_action_label: 'Assign',
    primary_action(values) {
        // console.log(values)
        frm.set_value("seat",values.Seat)
        frm.save()
        d.hide();
    }
});

d.show();
}, __("Actions"));
	},
});
