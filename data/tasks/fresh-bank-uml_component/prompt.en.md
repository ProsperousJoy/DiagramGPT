Bank Pesisir Nusantara is a fictional regional development bank owned by a provincial government. Its small-business loans are handled by a set of applications and connectors. The loan origination system handles registration, survey results, scoring, approvals and contracts, while the core banking system keeps savings accounts, disbursements and installment postings. Customers use a mobile app, and an ESB / API Gateway connects the mobile app, the loan origination system and the core system.

Create a UML component diagram of the software components of this bank and how they are wired together through their provided and required interfaces.

The components are "Mobile Banking App", "ESB API Gateway", "Loan Origination System", "Core Banking System", "SLIK Connector", "Dukcapil Connector", "Credit Scoring Module", "Notification Service", "Teller Application" and "Insurance Connector". Each component provides and requires interfaces, shown as separate interface nodes. A provided interface is an offer by the component, and a required interface is a need of the component. Assembly connectors join a required interface to a provided interface.

The "ESB API Gateway" provides the interface "Mobile API". The "Mobile Banking App" requires "Mobile API", and it has an assembly connector to the "ESB API Gateway", so that the app uses the gateway's API. The "ESB API Gateway" requires the interface "Loan Application API", which is provided by the "Loan Origination System". The "ESB API Gateway" also has an assembly connector to the "Loan Origination System".

The "Loan Origination System" provides "Loan Application API" and requires "Account API". The "Core Banking System" provides "Account API", so the "Loan Origination System" is wired to the "Core Banking System" through an assembly connector.

The "Loan Origination System" requires three interfaces from specialised components. It requires "Credit History Query", which is provided by the "SLIK Connector", and it requires "Identity Check", which is provided by the "Dukcapil Connector". It also requires "Scoring API", which is provided by the "Credit Scoring Module". Each of these three components is connected to the "Loan Origination System" by an assembly connector.

The "Loan Origination System" also requires "Notify API", which is provided by the "Notification Service", and it requires "Policy API", which is provided by the "Insurance Connector". Both of these components are connected to the "Loan Origination System" by assembly connectors.

The "Teller Application" requires "Payment Posting", which is provided by the "Core Banking System". It has an assembly connector to the "Core Banking System". In the other direction, the "Core Banking System" requires "Payment Alert", which is provided by the "Notification Service", and it has an assembly connector to the "Notification Service".

In short, the "Loan Origination System" is the central component. It is connected to the "ESB API Gateway" through the required "Loan Application API" and to the "Core Banking System" through "Account API". It is also connected to the "SLIK Connector", the "Dukcapil Connector", the "Credit Scoring Module", the "Notification Service" and the "Insurance Connector" through the interfaces described above.
