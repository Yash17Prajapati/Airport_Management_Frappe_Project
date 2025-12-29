// Copyright (c) 2025, Yash Prajapati and contributors
// For license information, please see license.txt

frappe.query_reports["Revenue By Airline"] = {
	"filters": [

	],
		formatter: function (value, row, column, data, default_formatter) {
	    value = default_formatter(value, row, column, data);

	    if (data && data.airline === "Total") {

	        // Hide index column cell
	        if (!column.fieldname) {
	            return "";
	        }
			console.log(column)
	        // Make Total row bold
	        return `<b>${value}</b>`;
	    }

	    return value;
	},
	
	// after_datatable_render: table_instance => {
	// 	frappe.query_report.datatable.removeColumn(0)
	// },
};
