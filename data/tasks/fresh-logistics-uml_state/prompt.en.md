PT Samudra Nusantara Logistik is a fictional freight forwarding company with its main hub in Surabaya, next to the Tanjung Perak port. It moves cargo between the islands of Indonesia, mostly by sea in containers, and it runs its own trucks for pickup and delivery. Every shipment goes through a set of statuses in the company's systems, from the quotation to the closed shipment.

Create a UML state machine diagram of the life of a shipment, from the first quotation to the closed shipment, showing the statuses and the transitions between them.

The diagram starts at an unlabelled initial state that leads to the state "Quoted". From "Quoted", the transition labelled "accept quotation [quote valid] / create shipment" goes to the state "Booked". A second transition from "Quoted", labelled "quote expired", goes to the state "Cancelled".

From "Booked", the transition labelled "assign driver / notify shipper" goes to the state "Pickup Scheduled". A second transition from "Booked", labelled "cancel booking / notify customer", goes to "Cancelled".

From "Pickup Scheduled", the transition labelled "driver confirms pickup / start tracking" goes to the state "Picked Up". From "Picked Up", the transition labelled "scan at warehouse / weigh packages" goes to the state "At Origin Warehouse".

From "At Origin Warehouse", the transition labelled "damage found / record damage report" goes to the state "Damaged". The transition labelled "claim settled" goes back from "Damaged" to "At Origin Warehouse". A second transition from "At Origin Warehouse", labelled "manifest closed [documents complete] / hand over to carrier", goes to the composite state "In Transit".

The composite state "In Transit" contains its own initial state, which leads to the substate "Customs Clearance". The transition labelled "customs cleared" goes from "Customs Clearance" to the substate "Loaded on Vessel". The transition labelled "vessel departs" goes from "Loaded on Vessel" to the substate "Sailing". The transition labelled "vessel arrives / discharge cargo" goes from "Sailing" to the substate "At Destination Port". Those four substates are inside "In Transit". Inside "In Transit" there is also an unlabelled history pseudostate, which remembers the last substate the shipment was in.

The composite state "In Transit" has a transition labelled "delay reported / notify recipient" that leaves it and goes to the state "Delayed". From "Delayed", the transition labelled "delay resolved" goes to the unlabelled history pseudostate inside "In Transit", so the shipment returns to the substate where it was before the delay.

From "At Destination Port", the transition labelled "port release / send delivery job" goes to the state "Out for Delivery". From "Out for Delivery", the transition labelled "delivery attempt" goes to an unlabelled choice pseudostate. From the choice, the transition labelled "[recipient signs] / capture proof of delivery" goes to "Delivered", and the transition labelled "[recipient absent]" goes to "Delivery Failed". From "Delivery Failed", the transition labelled "reschedule / send new delivery job" goes back to "Out for Delivery".

From "Delivered", the transition labelled "delivery confirmed / issue invoice" goes to the state "Invoiced". From "Invoiced", the transition labelled "payment received / close shipment" goes to an unlabelled final state. From "Cancelled", the transition labelled "booking closed" also goes to that same final state, so the final state is shared by the two paths.
