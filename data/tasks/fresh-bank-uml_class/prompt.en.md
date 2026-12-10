Bank Pesisir Nusantara is a fictional regional development bank owned by a provincial government. Its main branch gives small-business loans, such as People's Business Credit (KUR), and micro loans to traders, fishers and workshop owners. The bank keeps customers, savings accounts, loan applications, collateral, credit scores, loan contracts, repayment schedules, installments, insurance policies and approval decisions.

Create a UML class diagram of the information kept for small-business loans and the classes that work with it, including the external services the bank calls.

The abstract class "Customer" is the general concept of a bank customer. Two classes specialise it: "Individual Customer" and "Micro Business Owner" are both kinds of "Customer", shown with generalization arrows that point up to "Customer".

The "Customer" has an association labelled "owns" with "Savings Account". The "Customer" also has an association labelled "submits" with "Loan Application".

"Loan Application" is the central class. It is composed of "Credit Score": the loan application owns the credit score, and if the application is deleted, the credit score goes with it. "Loan Application" aggregates "Collateral", meaning that a collateral is part of the application but can exist separately. "Loan Application" has an association labelled "has status" with the enumeration "Loan Status". It also has an association labelled "leads to" with "Loan Contract".

"Approval Decision" has an association labelled "decides" with "Loan Application". "Credit Committee" has an association labelled "issues" with "Approval Decision".

"Loan Contract" is composed of "Repayment Schedule", which in turn is composed of "Installment". So a repayment schedule and its installments exist only as part of a loan contract. "Loan Contract" has an association labelled "covered by" with "Insurance Policy". It also has an association labelled "paid out by" with "Disbursement", and "Disbursement" has an association labelled "credits" with "Savings Account".

The abstract class "Bank Employee" is generalised by four classes: "Customer Service", "Account Officer", "Credit Analyst" and "Branch Manager". Each of these is a kind of bank employee, with the generalization arrow pointing from the specific class to "Bank Employee". "Branch" aggregates "Bank Employee", so a branch is a whole that groups its employees without owning them. "Credit Committee" aggregates "Branch Manager".

Each role relates to the loan application in its own way. "Account Officer" has an association labelled "surveys" with "Loan Application". "Credit Analyst" has an association labelled "analyses" with "Loan Application".

The external services are on the right side. "SLIK Adapter" realises the interface "Credit Bureau Service", and "Dukcapil Adapter" realises the interface "Identity Verification Service". "Customer Service" has a dependency labelled "uses" on "Identity Verification Service", and "Credit Analyst" has a dependency labelled "queries" on "Credit Bureau Service".
