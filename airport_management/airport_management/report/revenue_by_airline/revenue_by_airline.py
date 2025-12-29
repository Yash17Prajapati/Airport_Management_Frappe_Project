# Copyright (c) 2025, Yash Prajapati and contributors
# For license information, please see license.txt

import frappe
from collections import defaultdict

def execute(filters=None):
    columns = [
        {
            "fieldname": "airline",
            "label": "Airline",
            "fieldtype": "Link",
            "options": "Airline",
            "width": 300,
        },
        {
            "fieldname": "revenue",
            "label": "Revenue",
            "fieldtype": "Currency",
            "width": 150,
        },
    ]
    # airlines = frappe.get_all("Airline", fields=["name"]) # Prints Airline Values.
    # flights = frappe.get_all(
    #     "Airplane Flight",
    #     fields=["name", "airline"]
    # ) # Matching Airplane Flight name with Airline. {'name':Airplane Flight Name,'airline':Airline}
    # flight_to_airline = {f.name: f.airline for f in flights} # Matching {Airplane Flight name:Airline}
    # tickets = frappe.get_all(
    #     "Airplane Ticket",
    #     fields=["flight", "total_amount"],
    #     filters={"docstatus": ["=", 1]},
    # ) # Matching {Airplane Flight name: Total Amount } --> only of the submitted doctype
    airline_revenue = {
    a["name"]: 0
    for a in frappe.get_all("Airline", fields=["name"])
}
    airplane_map={
        a['name']:a['airline']
        for a in frappe.get_all('Airplane',fields=['name','airline'])
    }
    airplane_ticket=frappe.get_all('Airplane Ticket',fields=['flight.airplane','total_amount'],filters={'docstatus':1})
    for ticket in airplane_ticket:
        airline=airplane_map.get(ticket['airplane'])
        if airline:
            airline_revenue[airline]=airline_revenue.get(airline,0)+ticket['total_amount']
    print(airline_revenue)
    # result=[
    #     {'Airline':k,'Total Revenue':v}
    #     for k,v in airline_revenue.items()
    # ]
    # result.sort(key=lambda x: x['Total Revenue'],reverse=True)
    final_total_revenue=0
    # for total in result:
    #     final_total_revenue+=total['Total Revenue']
    # result.append({'Total':final_total_revenue})
    data=[
        {
            'airline':k,
            'revenue':v
        }
        for k,v in airline_revenue.items()
    ]
    # frappe.throw(data)
    data.sort(key=lambda x:x['revenue'],reverse=True)
    for res in data:
        final_total_revenue+=res.get('revenue')
        print(res.get('revenue'))
    
    # frappe.throw(str(final_total_revenue))
    # revenue_map = defaultdict(float)

    # for t in tickets:
    #     airline = flight_to_airline.get(t.flight)
    #     if airline:
    #         revenue_map[airline] += t.total_amount or 0
    # # frappe.throw(f'{revenue_map}')
    # data = []
    # total_revenue = 0

    # for a in airlines:
    #     revenue = revenue_map.get(a.name, 0)
    #     total_revenue += revenue
    #     data.append({
    #         "airline": a.name,
    #         "revenue": revenue,
    #     })
    # # frappe.throw(data)
    # # Sort by revenue DESC
    # data.sort(key=lambda x: x["revenue"], reverse=True)
    # # data.append({'Total':total_revenue})
    summary = [
        {
            "label": "Total Revenue",
            "value": final_total_revenue,
            "datatype": "Currency",
        }
    ]
    chart = {
        "data": {
            "labels": [row["airline"] for row in data],
            "datasets": [
                {
                    "name": "Revenue",
                    "values": [row["revenue"] for row in data],
                }
            ],
        },
        "type": "donut",
    }
    # data.append({
    #     'airline':'Total',
    #     'revenue':final_total_revenue
    # })

    return columns, data, None,chart,summary
