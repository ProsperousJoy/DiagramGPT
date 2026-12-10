PT Samudra Nusantara Logistik is a fictional freight forwarding company with its main hub in Surabaya, next to the Tanjung Perak port. It moves cargo between the islands of Indonesia, mostly by sea in containers, and it runs its own trucks for pickup and delivery. Dispatchers, drivers, warehouse staff and port agents are all employees of the company.

Create a UML activity diagram of how a freight booking is processed, from the received booking request to the closed shipment. The activity is divided into five partitions: "Customer Service", "Warehouse", "Dispatch", "Port Agent" and "Finance".

The activity starts at an initial node inside the partition "Customer Service". The flow goes to the action "Receive booking", then to the action "Prepare quotation", and then to a decision. If the decision is "rejected", the flow goes to the flow final node "Booking cancelled". If it is "accepted", the flow goes to the action "Create shipment", still in "Customer Service".

From "Create shipment" the flow goes to the action "Assign driver and vehicle" in the "Dispatch" partition, then to the action "Collect cargo" in the same partition, and then to the action "Weigh and receive cargo" in the "Warehouse" partition.

After weighing, a decision is taken in the "Warehouse" partition. If the cargo is "damaged", the flow goes to the action "Record damage report" in "Warehouse", and then to the action "Notify shipper", which is in "Customer Service". If the cargo is "intact", the flow goes directly to a merge node in the "Warehouse" partition. The flow from "Notify shipper" also goes into that merge node.

From the merge node the flow goes to a fork in the "Warehouse" partition, which splits the activity into two parallel branches. One branch goes to the action "Consolidate packages" in "Warehouse". The other goes to the action "Book vessel space" in the "Port Agent" partition. Both branches are joined at a join node in the "Port Agent" partition, and the flow then goes to the action "Create manifest", which is in "Warehouse".

The action "Create manifest" has a control flow to a merge node in the "Port Agent" partition, and it also has an object flow to the object node "Manifest", which is in "Warehouse". The object "Manifest" has an object flow to the action "Submit customs declaration" in "Port Agent". The merge node in "Port Agent" also has a control flow into "Submit customs declaration", so the declaration is reached from both the manifest and the query path.

After the declaration, a decision is taken in the "Port Agent" partition. If the customs status is "cleared", the flow goes to the action "Ship cargo to destination hub", which is in "Port Agent". If the status is "queried", the flow goes to the action "Resolve customs query", also in "Port Agent", and from there back into the merge node before "Submit customs declaration".

The action "Ship cargo to destination hub" has a control flow into a merge node in the "Dispatch" partition, and this merge node leads to the action "Deliver to recipient", also in "Dispatch". After delivery a decision is taken. If the delivery status is "delivered", the flow goes to the action "Capture proof of delivery" in "Dispatch". If the recipient is "absent", the flow goes to the action "Reschedule delivery", also in "Dispatch", and from there back into the merge node before "Deliver to recipient".

The action "Capture proof of delivery" has an object flow to the object node "Proof of delivery" in "Dispatch", and that object has an object flow to the action "Issue invoice" in the "Finance" partition. From "Issue invoice" the control flow goes to the action "Receive payment", also in "Finance", and the activity ends with the activity final node "Shipment closed" in "Finance".
