PT Samudra Nusantara Logistik is a fictional freight forwarding company with its main hub in Surabaya, next to the Tanjung Perak port. It moves cargo between the islands of Indonesia, mostly by sea in containers, and it runs its own trucks for pickup and delivery. Customers book through the company, and air cargo goes out from Juanda airport.

Create a BPMN collaboration diagram of how a shipper's cargo is booked, moved and billed from booking to closed shipment. The diagram has three pools: "Shipper", "Samudra Nusantara Logistik" and "Shipping Line".

The pool "Shipper" starts with the start event "Cargo ready". The shipper performs the task "Send booking request", then waits at the intermediate message event "Quotation received". After that the shipper performs the task "Accept quotation" and the task "Pay invoice", and the pool ends with the end event "Shipment settled".

The pool "Samudra Nusantara Logistik" is divided into five lanes: "Customer Service", "Warehouse", "Dispatch", "Port Agent" and "Finance".

In the "Customer Service" lane, the process starts with the message start event "Booking request received", which receives the message "booking request" from the "Send booking request" task of the "Shipper" pool. The flow goes to the send task "Prepare quotation", which sends the message "quotation" to the "Quotation received" event in the "Shipper" pool. The flow then goes to the receive task "Await acceptance", which waits for the message "acceptance" from the "Accept quotation" task of the "Shipper" pool. A boundary event named "No reply in 48 hours" is attached to "Await acceptance". When this timer-like boundary event fires, the flow goes to the end event "Booking lapsed". If the acceptance arrives, the flow goes to the task "Create shipment" in the same lane.

From "Create shipment", the flow goes to the task "Assign driver and vehicle" in the "Dispatch" lane, then to the task "Collect cargo" in the same lane, and then to the task "Weigh and receive cargo" in the "Warehouse" lane.

In the "Warehouse" lane, the decision "Cargo damaged?" follows. On "yes" the flow goes to the task "Record damage report", and then into an unlabelled merge point. On "no" the flow goes directly to that merge point. The merge point leads to an unlabelled parallel fork, which starts two concurrent paths. One path goes to the task "Consolidate packages" in the "Warehouse" lane. The other goes to the send task "Book vessel space", which is in the "Port Agent" lane.

Both paths join at an unlabelled parallel join in the "Port Agent" lane. The flow then goes to the task "Submit customs declaration", also in the "Port Agent" lane, and then to the intermediate message event "Bill of lading received". From there the flow goes to the task "Deliver to recipient" and then to the task "Capture proof of delivery", both in the "Dispatch" lane. The flow then goes to the send task "Issue invoice" in the "Finance" lane, then to the receive task "Confirm payment" in the same lane, and the process ends with the end event "Shipment closed".

The pool "Shipping Line" also has a message start event, "Space request received". It receives the message "space request" from the "Book vessel space" task in the "Port Agent" lane. The flow then goes to the task "Issue bill of lading", which sends the message "bill of lading" to the "Bill of lading received" event in the "Port Agent" lane. The pool ends with the end event "Vessel booked".

The "Issue invoice" task in the "Finance" lane sends the message "invoice" to the "Pay invoice" task of the "Shipper" pool. The "Pay invoice" task in turn sends the message "payment" to the "Confirm payment" task in the "Finance" lane.
