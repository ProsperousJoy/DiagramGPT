PT Samudra Nusantara Logistik is a fictional freight forwarding company with its main hub in Surabaya, next to the Tanjung Perak port. Its software is built around a Transport Management System (TMS), which manages shipments, manifests, routes and vehicles, and a Warehouse Management System. Around the TMS there are smaller services for the API, tracking, billing, notifications, customs and payments, and a message broker passes events between them.

Create a UML component diagram of the software components of the company and how they are wired together through their provided and required interfaces.

The components are "Customer Tracking Portal", "API Gateway", "Transport Management System", "Warehouse Management System", "Driver Mobile App", "Message Broker", "Billing Service", "Notification Service", "Customs Gateway", "Payment Adapter", "Courier Integration" and "Tracking Service". Each interface is shown as a separate provided interface, which the component offers, and a separate required interface, which the component needs. An assembly connector runs from the component that requires an interface to the component that provides it.

The "Tracking Service" provides the interface "Tracking API", which the "Customer Tracking Portal" requires. The portal is connected to the "Tracking Service" by an assembly connector.

The "API Gateway" provides "Public API", which the "Customer Tracking Portal" requires, and the portal is also connected to the "API Gateway" by an assembly connector. The "Transport Management System" provides "Shipment API", which the "API Gateway" requires, and the gateway is connected to the TMS by an assembly connector.

The "Transport Management System" provides "Job API", which the "Driver Mobile App" requires, and the app is connected to the TMS by an assembly connector. The "Warehouse Management System" provides "Inventory API", which the "Transport Management System" requires, and the TMS is connected to the WMS by an assembly connector.

The "Message Broker" provides "Event Publish", which the "Transport Management System" requires, and the TMS is connected to the broker by an assembly connector. The "Message Broker" also provides "Tracking Events" and "Notification Events". The "Tracking Service" requires "Tracking Events", and the "Notification Service" requires "Notification Events". The "Tracking Service" and the "Notification Service" are each connected to the "Message Broker" by an assembly connector.

The "Billing Service" provides "Billing API", which the "Transport Management System" requires, and the TMS is connected to the "Billing Service" by an assembly connector. The "Payment Adapter" provides "Payment API", which the "Billing Service" requires, and the billing service is connected to the "Payment Adapter" by an assembly connector.

The "Customs Gateway" provides "Customs API", which the "Transport Management System" requires, and the TMS is connected to the "Customs Gateway" by an assembly connector. The "Courier Integration" provides "Courier API", which the "Transport Management System" also requires, and the TMS is connected to the "Courier Integration" by an assembly connector.

In short, the "Transport Management System" is the central component. It is connected to the "Warehouse Management System", the "Message Broker", the "Billing Service", the "Customs Gateway" and the "Courier Integration" through its required interfaces, and it provides the APIs used by the "API Gateway" and the "Driver Mobile App".
