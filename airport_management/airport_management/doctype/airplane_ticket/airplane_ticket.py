# Copyright (c) 2025, Yash Prajapati and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
import random
import re

class AirplaneTicket(Document):
	def validate(self):
		seen=set()
		unique_rows=[]
		for row in self.add_ons:
			key=row.item
			if key not in seen:
				seen.add(key)
				unique_rows.append(row)
		self.add_ons=unique_rows
		cleaned=re.sub(r"[^0-9.]","",str(self.flight_price))
		self.flight_price=float(cleaned)
		self.total_amount = self.flight_price + sum([row.amount for row in self.add_ons])
	def before_submit(self):
		if(self.status!="Boarded"):
			frappe.throw(f"Please change the status to boarded.Current Status:{self.status}")
	def before_insert(self):
		
