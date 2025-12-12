import frappe
import random

def execute():
    tickets = frappe.get_all("Airplane Ticket", fields=['name','Seat'])
    for ticket in tickets:
        if(not ticket['Seat']):
            seat_assign=f"{random.randint(1,100)}{random.choice(['A','B','C','D','E'])}"
            frappe.db.set_value("Airplane Ticket", ticket["name"], "Seat", seat_assign)
