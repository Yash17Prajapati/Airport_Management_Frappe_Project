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
		airplane=frappe.db.get_value("Airplane Flight",self.flight,"airplane")
		if not airplane:
			return
		capacity=frappe.db.get_value("Airplane",airplane,"capacity")
		booked_tickets=frappe.db.count("Airplane Ticket",{"flight":self.flight,"docstatus":['<',2]})
		if(booked_tickets>=capacity):
			frappe.throw(f'Cannot create ticket. Airplane capacity({capacity}) has been fully booked.')
	def before_submit(self):
		if(self.status!="Boarded"):
			frappe.throw(f"Please change the status to boarded.Current Status:{self.status}")
	# def before_insert(self):
	# 	pass
