PT Samudra Nusantara Logistik is a fictional freight forwarding company based in Surabaya, next to the Tanjung Perak port. It moves cargo between the islands of Indonesia and runs its own trucks for pickup and delivery.

Create a UML sequence diagram of one shipment from the shipper's request to the payment. The lifelines are "Shipper", "Customer Service", "Warehouse Staff", "Dispatcher", "Driver", "Port Agent", "Recipient", "Finance Officer", "Transport Management System", "Warehouse Management System", "Driver Mobile App", "Message Broker", "Customer Tracking Portal", "INSW Customs System", "Shipping Line" and "Payment Bank". Messages are numbered 1 to 41 in the order they are sent.

1. Synchronous call from "Shipper" to "Customer Service", labelled "Request booking".
2. Synchronous call from "Customer Service" to "Transport Management System", labelled "Create shipment".
3. Reply from "Transport Management System" to "Customer Service", labelled "Shipment number".
4. Asynchronous message from "Customer Service" to "Shipper", labelled "Send quotation".
5. Asynchronous message from "Shipper" to "Customer Service", labelled "Accept quotation".
6. Synchronous call from "Dispatcher" to "Transport Management System", labelled "Assign driver and vehicle".
7. Asynchronous message from "Transport Management System" to "Message Broker", labelled "Publish pickup job".
8. Asynchronous message from "Message Broker" to "Driver Mobile App", labelled "Push pickup job".
9. Synchronous call from "Driver" to "Driver Mobile App", labelled "Confirm pickup".
10. Asynchronous message from "Driver Mobile App" to "Message Broker", labelled "Publish tracking event".
11. Asynchronous message from "Message Broker" to "Customer Tracking Portal", labelled "Update tracking".
12. Synchronous call from "Shipper" to "Customer Tracking Portal", labelled "Check status".
13. Reply from "Customer Tracking Portal" to "Shipper", labelled "Tracking events".
14. Synchronous call from "Driver" to "Warehouse Staff", labelled "Hand over cargo".
15. Synchronous call from "Warehouse Staff" to "Warehouse Management System", labelled "Scan and weigh package".
16. Reply from "Warehouse Management System" to "Warehouse Staff", labelled "Package registered".

An alternative frame labelled "damaged / intact" is shown as a separate frame, not drawn around any message. Its messages follow:

17. Synchronous call from "Warehouse Staff" to "Warehouse Management System", labelled "Record damage".
18. Asynchronous message from "Warehouse Management System" to "Customer Service", labelled "Notify damage".
19. Asynchronous message from "Customer Service" to "Shipper", labelled "Report damage".

20. Asynchronous message from "Warehouse Management System" to "Message Broker", labelled "Publish received event". A separate loop frame labelled "for each package" is shown beside this message.
21. Synchronous call from "Warehouse Staff" to "Warehouse Management System", labelled "Create manifest".
22. Asynchronous message from "Warehouse Management System" to "Transport Management System", labelled "Send manifest".
23. Synchronous call from "Port Agent" to "Shipping Line", labelled "Book vessel space".
24. Reply from "Shipping Line" to "Port Agent", labelled "Booking confirmation".

An alternative frame labelled "cleared / queried" is shown as a separate frame, not drawn around any message. Its messages follow:

25. Synchronous call from "Port Agent" to "INSW Customs System", labelled "Submit customs declaration".
26. Reply from "INSW Customs System" to "Port Agent", labelled "Release approval".
27. Synchronous call from "Port Agent" to "INSW Customs System", labelled "Answer query", used when customs has queried the declaration.

28. Asynchronous message from "Port Agent" to "Transport Management System", labelled "Update clearance status".
29. Asynchronous message from "Transport Management System" to "Message Broker", labelled "Publish clearance event".
30. Synchronous call from "Dispatcher" to "Transport Management System", labelled "Plan delivery route".
31. Asynchronous message from "Transport Management System" to "Driver Mobile App", labelled "Send delivery job".
32. Synchronous call from "Driver" to "Recipient", labelled "Deliver cargo".
33. Reply from "Recipient" to "Driver", labelled "Sign receipt".

An alternative frame labelled "recipient present / absent" is shown as a separate frame, not drawn around any message. Its messages follow:

34. Synchronous call from "Driver" to "Driver Mobile App", labelled "Capture proof of delivery".
35. Asynchronous message from "Driver Mobile App" to "Transport Management System", labelled "Upload proof of delivery".
36. Asynchronous message from "Driver" to "Dispatcher", labelled "Report failed delivery", used when the recipient is absent.

37. Synchronous call from "Finance Officer" to "Transport Management System", labelled "Issue invoice".
38. Asynchronous message from "Finance Officer" to "Shipper", labelled "Send invoice".

An optional frame labelled "payment overdue" is shown as a separate frame, not drawn around any message. Its messages follow:

39. Asynchronous message from "Finance Officer" to "Shipper", labelled "Send reminder".

40. Synchronous call from "Shipper" to "Payment Bank", labelled "Transfer payment".
41. Asynchronous message from "Payment Bank" to "Transport Management System", labelled "Confirm payment".
