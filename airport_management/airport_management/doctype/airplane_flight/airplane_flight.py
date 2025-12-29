# Copyright (c) 2025, Yash Prajapati and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.website.website_generator import WebsiteGenerator


class AirplaneFlight(WebsiteGenerator):
	def on_submit(self):
		if(self.status!='Completed'):
			self.status="Completed"
