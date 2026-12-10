PT Samudra Nusantara Logistik is a fictional freight forwarding company with its main hub in Surabaya, next to the Tanjung Perak port. It moves cargo between the islands of Indonesia, mostly by sea in containers, and it runs its own trucks for pickup and delivery. Shippers book and pay for the shipments, recipients receive them and follow them online, and the company's staff, the customs system INSW and the payment bank take part in each step.

Create a UML use case diagram of the "Logistics Platform", showing which actors use which use cases and how the use cases relate to each other.

The system boundary is "Logistics Platform". Inside it are the use cases "Request booking", "Get quotation", "Schedule pickup", "Assign driver and vehicle", "Receive and weigh cargo", "Record damage report", "Create manifest", "Submit customs declaration", "Track shipment", "Deliver shipment", "Reschedule delivery", "Capture proof of delivery", "Issue invoice" and "Process payment".

The actors "Customer", "Shipper", "Recipient", "Customer Service", "Warehouse Staff", "Dispatcher", "Driver", "Port Agent", "Finance Officer", "Payment Bank" and "INSW Customs System" are shown outside the boundary.

"Shipper" and "Recipient" are both kinds of "Customer", shown with generalization arrows that point to "Customer".

The associations are as follows. "Shipper" and "Customer Service" are both associated with "Request booking". "Customer Service" is also associated with "Get quotation". "Dispatcher" is associated with "Schedule pickup" and with "Assign driver and vehicle". "Warehouse Staff" is associated with "Receive and weigh cargo", with "Record damage report" and with "Create manifest". "Port Agent" and "INSW Customs System" are both associated with "Submit customs declaration".

"Shipper" and "Recipient" are both associated with "Track shipment". "Driver" is associated with "Deliver shipment" and with "Capture proof of delivery". "Recipient" is also associated with "Deliver shipment". "Finance Officer" is associated with "Issue invoice" and with "Process payment". "Payment Bank" and "Shipper" are both associated with "Process payment".

The include relationships are as follows. "Request booking" includes "Get quotation", so each booking requires a quotation. "Schedule pickup" includes "Assign driver and vehicle". "Deliver shipment" includes "Capture proof of delivery". In each case the arrow points from the including use case to the included use case.

Two extend relationships exist. "Record damage report" extends "Receive and weigh cargo", because recording a damage report is an optional addition to receiving cargo. "Reschedule delivery" extends "Deliver shipment", because rescheduling happens only when delivery is not possible. In each case the arrow points from the extending use case to the base use case.
