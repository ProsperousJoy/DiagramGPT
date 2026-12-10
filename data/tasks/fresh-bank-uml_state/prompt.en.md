Bank Pesisir Nusantara is a fictional regional development bank owned by a provincial government. Its small-business loans are paid back in monthly installments. An application can be cancelled by the customer while it is a draft or when the offer expires, and a loan that falls behind on installments becomes overdue until the arrears are paid.

Create a UML state machine diagram of the life of a small-business loan application, from the draft to the closed loan.

The diagram starts at an unlabelled initial state that leads to the state "Draft". From "Draft", the transition labelled "submit [documents complete] / register in LOS" goes to the state "Submitted". A second transition from "Draft" labelled "withdraw" goes to the state "Cancelled".

From "Submitted", the transition labelled "start review" goes to the composite state "Under Review". The composite state contains its own substates and its own initial state. The initial state of "Under Review" leads to the substate "KYC Check". The transition labelled "e-KTP verified / request SLIK report" goes from "KYC Check" to the substate "SLIK Check". The transition labelled "SLIK acceptable" goes from "SLIK Check" to the substate "Collateral Survey". The transition labelled "collateral sufficient / calculate credit score" goes from "Collateral Survey" to the substate "Credit Analysis". All four substates are inside "Under Review", and the composite state has no other substates.

Two transitions leave the composite state "Under Review". The one labelled "check failed / notify customer" goes to "Rejected". The one labelled "analysis done / send recommendation" goes to the state "Awaiting Approval".

From "Awaiting Approval", the transition labelled "decision made" goes to the choice pseudostate "Decision". From "Decision", the transition labelled "[approved] / notify customer" goes to "Approved", and the transition labelled "[rejected] / notify customer" goes to "Rejected".

From "Approved", the transition labelled "customer signs / bind collateral" goes to "Contract Signed". A second transition from "Approved" labelled "offer expired" goes to "Cancelled".

From "Contract Signed", the transition labelled "disburse / generate repayment schedule" goes to the composite state "Active Loan". "Active Loan" contains its own initial state, which leads to the substate "Current". From "Current", the transition labelled "installment missed [due date passed]" goes to the substate "Overdue". From "Overdue", the transition labelled "pay installment [arrears paid]" goes back to "Current". Both "Current" and "Overdue" are inside "Active Loan".

The transition labelled "last installment paid" leaves the composite state "Active Loan" and goes to the state "Closed". From "Closed", an unlabelled transition goes to a final state.

"Rejected" and "Cancelled" each have an unlabelled transition that goes to a second final state, which is shared by both. So the diagram has two final states: one reached from "Closed", and one reached from "Rejected" and "Cancelled".
