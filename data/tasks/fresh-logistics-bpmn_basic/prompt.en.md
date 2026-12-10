PT Samudra Nusantara Logistik is a fictional freight forwarding company with its main hub in Surabaya, next to the Tanjung Perak port. It moves cargo between the islands of Indonesia, mostly by sea in containers, while urgent cargo goes by air from Juanda airport. The company runs its own trucks for pickup and delivery.

Create a BPMN process diagram of how the company handles a booking from the moment the booking request arrives until the shipment is closed.

The process starts with the start event "Booking request received". The flow goes to the task "Record booking", then to the task "Prepare quotation", and then to the decision "Quote accepted?". If the answer is "no", the flow goes directly to the end event "Booking cancelled". If the answer is "yes", the flow goes to the task "Schedule pickup", then to the task "Collect cargo", and then to the task "Weigh and receive cargo".

After weighing, the decision "Cargo damaged?" is taken. On "yes" the flow goes to the task "Record damage report", and from there to the task "Notify shipper". On "no" the flow goes directly to an unlabelled merge point. The flow from "Notify shipper" also goes into that merge point, so both paths join there. From the merge point the flow goes to the task "Consolidate packages", and then to the task "Create manifest".

After the manifest, the decision "Air or sea?" is taken. On "air" the flow goes to the task "Book air freight". On "sea" the flow goes to the task "Book sea container". Both booking tasks flow into an unlabelled merge point, which continues to a second unlabelled merge point, and from there to the task "Submit customs declaration".

After the customs declaration, the decision "Customs cleared?" is taken. On "yes" the flow goes to the task "Transport to destination hub". On "no" the flow goes to the task "Resolve customs query", and from there back to the second unlabelled merge point, so the declaration is handled again after the query is answered. The flow from "Transport to destination hub" goes into a third unlabelled merge point, which leads to the task "Deliver to recipient".

After delivery the decision "Delivered?" is taken. On "yes" the flow goes to the task "Capture proof of delivery", and then to the task "Issue invoice", then to the task "Receive payment", and the process ends with the end event "Shipment closed". On "no" the flow goes to the task "Reschedule delivery", and from there back into the third unlabelled merge point, so the delivery is attempted again.

All tasks, decisions and events are placed directly in one process, with no lanes or pools, and every flow has a single direction from the element where it starts to the element where it ends.
