Tiket Nusa sells tickets for local music concerts and festivals. Attendees buy online with an e-wallet and enter at the gate by showing a QR code on their phone. The organiser has a box office team that handles orders and a gate team that checks tickets on the day.

Create a BPMN collaboration diagram of the purchase and entry process between an attendee and the organiser.

The first pool, labelled "Attendee", starts with the start event "Wants a ticket". The attendee does the task "Choose ticket", then "Pay via e-wallet", then the receive task "Receive e-ticket", then "Show QR at gate", and the process ends with the end event "Attends event".

The second pool, labelled "Organizer", has two lanes: "Box Office" and "Gate Staff". In the "Box Office" lane, the message start event "Order received" starts the flow to "Reserve seat", followed by the receive task "Receive payment". The flow then enters an unlabelled parallel gateway that splits into two paths. One path goes to "Generate QR code" and the other to "Update seat map"; both paths meet at a second unlabelled parallel gateway. From there the flow goes to the send task "Send e-ticket" and ends at the end event "Ticket sent". In the "Gate Staff" lane, the message start event "QR presented" starts the flow to "Scan ticket", and the process ends at the end event "Attendee admitted".

Four message flows cross between the pools. "Choose ticket" sends a message to "Order received". "Pay via e-wallet" sends a message to "Receive payment". "Send e-ticket" sends a message to "Receive e-ticket". "Show QR at gate" sends a message to "QR presented".
