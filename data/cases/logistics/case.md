# Case: PT Samudra Nusantara Logistik (Surabaya)

PT Samudra Nusantara Logistik is a fictional freight forwarding company with its main hub in Surabaya, next to the Tanjung Perak port. It moves cargo between the islands of Indonesia, for example from Surabaya to Makassar, Balikpapan and Jayapura. Most cargo goes by sea in containers, urgent cargo goes by air from Juanda airport. The company runs its own trucks for pickup and delivery.

## People and roles

A Customer is either a Shipper, who sends cargo, or a Recipient, who receives it. Customer Service handles booking requests and prepares quotations. Warehouse Staff receive, scan, weigh and consolidate packages at the Warehouse. The Dispatcher plans routes and assigns a Driver and a Vehicle. The Driver collects cargo from the Shipper and delivers it to the Recipient. The Port Agent works at the port, books vessel space and handles customs clearance. The Finance Officer issues Invoices and checks payments. Dispatchers, Drivers, Warehouse Staff and Port Agents are all Employees.

## Process from booking to delivery

1. The Shipper sends a booking request. Customer Service records the booking, creates the Shipment and prepares a Quotation. The Quotation is valid for 48 hours. If the Shipper does not reply in that time, the booking lapses. If the Shipper rejects it, the booking is cancelled.
2. After acceptance the Dispatcher schedules a pickup and assigns a Driver and a Vehicle. The Driver collects the cargo on the pickup date.
3. At the Warehouse, Warehouse Staff weigh and receive each Package and scan it. If a package is damaged, they record a damage report and Customer Service notifies the Shipper.
4. Packages are consolidated and a Manifest is created. The Port Agent books vessel space with the Shipping Line while the packages are consolidated.
5. The Port Agent submits a Customs Declaration. If customs raises a query, the agent resolves it and submits again. After clearance the cargo is loaded on the vessel, sails, and is discharged at the destination port. The Shipping Line issues a bill of lading. Delays are reported and the Recipient is notified.
6. For the last mile a Dispatcher plans the delivery route. A Driver delivers to the Recipient, who signs the receipt. The Driver captures the Proof of Delivery in the app. If the Recipient is absent, the delivery is rescheduled. For remote destinations the shipment is handed over to a Partner Courier.
7. The Finance Officer issues an Invoice with Invoice Lines and sends it to the Shipper. The Shipper pays through the Payment Bank. If payment is overdue, a reminder is sent. The shipment is then closed.

## Information kept

The company keeps Customers, Shipments (shipment number, service type sea or air, status), Packages (weight, volume), Manifests, Vehicles, Routes, Invoices and Payments, and Tracking Events. A Shipment has the statuses Quoted, Booked, Pickup Scheduled, Picked Up, At Origin Warehouse, In Transit, Out for Delivery, Delivered, Invoiced, Damaged, Delayed, Delivery Failed and Cancelled. In Transit covers Customs Clearance, Loaded on Vessel, Sailing and At Destination Port.

## External parties

The Shipping Line sells vessel space and issues the bill of lading. The INSW Customs System is the national single window used for customs declarations. The Payment Bank processes invoice payments. Partner Couriers deliver to places the company does not serve itself.

## IT systems and infrastructure

The Transport Management System (TMS) manages Shipments, Manifests, Routes and Vehicles. The Warehouse Management System (WMS) handles receiving, weighing and stock, using Warehouse Scanners. The Driver Mobile App runs on a Driver Smartphone, shows delivery jobs, records proof of delivery and sends GPS positions over the Mobile Network. The Customer Tracking Portal lets Shippers and Recipients follow a shipment on the web.

Around the TMS there are smaller services: an API Gateway, a Tracking Service, a Billing Service, a Notification Service, a Customs Gateway to INSW, a Payment Adapter for the bank and a Courier Integration for partner couriers. A Message Broker passes events between them. Everything runs on a Cloud Hosting Platform with a Database Server and the Message Broker as system software. The platform offers a Hosting Service and a Messaging Service to the applications.
