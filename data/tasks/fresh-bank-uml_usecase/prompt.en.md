Bank Pesisir Nusantara is a fictional regional development bank owned by a provincial government. Its main branch gives small-business loans, such as People's Business Credit (KUR), to traders, fishers and workshop owners. Customers apply online or at the branch, and the staff of the branch, the civil registry Dukcapil and the credit history system SLIK of OJK all take part in the loan process.

Create a UML use case diagram of the "Small Business Loan System", showing which actors use which use cases and how the use cases relate to each other.

The system boundary is "Small Business Loan System". Inside it are the use cases "Submit loan application", "Register application", "Verify identity", "Check SLIK", "Survey collateral", "Analyse credit", "Approve loan", "Request committee approval", "Reject application", "Sign loan contract", "Register credit life insurance", "Disburse loan", "Generate repayment schedule" and "Pay installment".

The actor "Customer" is outside the boundary. It is associated with three use cases: "Submit loan application", "Sign loan contract" and "Pay installment".

The actor "Bank Employee" is a general actor, and six actors are specialised from it through generalization arrows that point to "Bank Employee". These are "Customer Service", "Account Officer", "Credit Analyst", "Branch Manager", "Loan Administration" and "Teller".

Each specialised actor is associated with the use cases it performs. "Customer Service" is associated with "Register application". "Account Officer" is associated with "Survey collateral". "Credit Analyst" is associated with "Analyse credit". "Branch Manager" is associated with "Approve loan" and with "Reject application". "Loan Administration" is associated with "Disburse loan" and with "Register credit life insurance". "Teller" is associated with "Pay installment".

The actor "Credit Committee" is associated with the use case "Request committee approval". The external actor "Dukcapil" is associated with "Verify identity", and the external actor "OJK SLIK" is associated with "Check SLIK".

Several relationships exist between use cases. "Register application" includes "Verify identity", which means that the registration always performs the identity check. "Analyse credit" includes "Check SLIK", so the credit analysis always performs the SLIK check. "Disburse loan" includes "Generate repayment schedule", so each disbursement generates the schedule.

Two use cases extend "Approve loan". The use case "Request committee approval" extends "Approve loan", because a larger loan adds the committee step to the approval. The use case "Reject application" also extends "Approve loan", because a refusal is a variant of the approval outcome. In each case the arrow points from the extending use case to "Approve loan".

The use case "Sign loan contract" has no relationship to other use cases other than its association with the "Customer".
