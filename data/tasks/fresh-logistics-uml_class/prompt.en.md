PT Samudra Nusantara Logistik is a fictional freight forwarding company with its main hub in Surabaya, next to the Tanjung Perak port. It moves cargo between the islands of Indonesia, mostly by sea in containers, and it runs its own trucks for pickup and delivery. The company keeps customers, shipments, packages, manifests, vehicles, routes, invoices, payments and tracking events, and it works with a shipping line, a customs system and partner couriers.

Create a UML class diagram of the information the company keeps for freight forwarding and the classes that work with it, including the payment interface and the adapter that implements it.

The abstract class "Party" is the general concept of a person or company in a transaction. Two classes are specialised from it: "Customer" and "Employee" are both kinds of "Party", shown with generalization arrows that point up to "Party". The class "Employee" is in turn generalised by four classes: "Driver", "Dispatcher", "Warehouse Staff" and "Port Agent". Each of them is a kind of employee.

The class "Shipment" is the central class. It has two specialised classes: "Sea Shipment" and "Air Shipment" are both kinds of "Shipment", with generalization arrows that point to "Shipment".

"Shipment" is composed of "Package", which means that a package belongs to exactly one shipment and is destroyed with it, labelled "contains". "Shipment" is also composed of "Tracking Event", labelled "logs", and of "Proof of Delivery", labelled "confirmed by".

"Invoice" is composed of "Invoice Line", labelled "has". So an invoice line exists only as part of an invoice.

"Manifest" aggregates "Shipment", labelled "groups". So a manifest groups shipments, but the shipments can exist without it. "Warehouse" aggregates "Warehouse Staff", labelled "employs", so the warehouse groups the warehouse staff without owning them.

Several associations link the business objects. "Customer" is associated with "Shipment", labelled "books", and with "Quotation", labelled "requests". "Quotation" is associated with "Shipment", labelled "leads to". "Shipment" is associated with "Invoice", labelled "billed by". "Invoice" is associated with "Payment", labelled "settled by". "Shipment" is also associated with "Customs Declaration", labelled "cleared by", and with the enumeration "Shipment Status", labelled "has status". The "Port Agent" is associated with "Customs Declaration", labelled "submits".

"Manifest" is associated with "Vehicle", labelled "carried by", and with "Route", labelled "follows". "Driver" is associated with "Vehicle", labelled "drives". "Dispatcher" is associated with "Manifest", labelled "plans". "Sea Shipment" is associated with "Shipping Line", labelled "sails with". "Shipment" is associated with "Partner Courier", labelled "handed to", and with "Warehouse", labelled "received at".

The payment part is on the right side. The interface "Payment Service" is realised by the class "Bank Payment Adapter", so the adapter implements the interface. The class "Payment" has a dependency labelled "uses" on the interface "Payment Service".
