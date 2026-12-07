Tiket Nusa is a small organiser that sells tickets for concerts and festivals. Its ticketing application is built from several components: a ticket portal used by buyers, an order service, a payment adapter, a ticket generator, a notification service and a gate scanner application.

Create a UML component diagram of the ticketing system.

The components are "Ticket Portal", "Order Service", "Payment Adapter", "Ticket Generator", "Notification Service" and "Gate Scanner". Each component offers or needs small interfaces, drawn as separate nodes. "Order Service" provides the interface "IOrder", and "Payment Adapter" provides "IPayment". "Ticket Generator" provides "ITicket" and also provides "IValidate". "Notification Service" provides "INotify". The "Ticket Portal" requires "IOrder", "Order Service" requires "IPayment" and "ITicket", "Ticket Generator" requires "INotify", and "Gate Scanner" requires "IValidate".

The components are also connected by assembly links, each starting from the component that uses the other. "Ticket Portal" is assembled with "Order Service", and "Order Service" is assembled with "Payment Adapter" and with "Ticket Generator". "Ticket Generator" is assembled with "Notification Service", and "Gate Scanner" is assembled with "Ticket Generator".
