# Case: Small-business loans at Bank Pesisir Nusantara, Cabang Utama

Bank Pesisir Nusantara (BPN) is a fictional regional development bank (BPD style) owned by a provincial government. This case describes one main branch and its small-business loan business: People's Business Credit (KUR) and micro loans for traders, fishers and workshop owners. Loans are small and paid back in monthly installments.

## People and roles
- The **Customer** is a small-business owner who wants working capital or equipment finance.
- **Customer Service** receives the application and the documents, registers the application and performs the identity check.
- The **Account Officer** visits the business and surveys the collateral, usually a land certificate.
- The **Credit Analyst** studies the financial situation of the business and calculates the credit score.
- The **Branch Manager** approves loans up to Rp 50 million. Larger loans go to the **Credit Committee**.
- **Loan Administration** prepares the contract, registers the insurance and disburses the money.
- The **Teller** accepts installment payments at the counter.

## Process from application to disbursement
1. The customer submits an application. Customer Service registers it in the loan origination system and checks that the documents are complete. If something is missing, the customer is asked to bring it, and the check is repeated.
2. KYC: Customer Service verifies the e-KTP of the customer with Dukcapil. If the e-KTP is not valid, the application is rejected.
3. Customer Service requests a SLIK report from OJK, the credit history register. If the history is not acceptable, the application is rejected. When OJK does not answer within three days, Customer Service follows up with OJK and sends the request again.
4. The Account Officer surveys the collateral (rejecting the application if it is insufficient) while, at the same time, the Credit Analyst calculates the credit score. When both are finished, the Credit Analyst analyses the credit and writes a recommendation.
5. Approval: if the amount is above Rp 50 million, the Credit Committee approves; otherwise the Branch Manager approves. The decision is either approved or rejected.
6. Rejection path: the customer is notified of the rejection and the application is closed as rejected.
7. If the loan is approved, the customer is offered a loan contract and signs it. A notary binds the collateral, and Loan Administration registers credit life insurance with the insurance company.
8. Disbursement: Loan Administration disburses the loan to the savings account of the customer in the core banking system, and a repayment schedule with monthly installments is generated. The customer is notified by SMS and the mobile banking app.
9. Repayment: the customer pays every installment at the teller or through mobile banking. If an installment is missed, the loan becomes overdue until the arrears are paid. After the last installment the loan is closed.

## Information kept
The bank keeps **customers**, **savings accounts**, **loan applications** with their status (draft, submitted, under review, awaiting approval, approved, rejected, cancelled), **collateral**, **credit scores**, **loan contracts**, **repayment schedules**, **installments**, insurance policies and approval decisions. An application can be cancelled by the customer while it is a draft or when the offer expires.

## External parties
- **OJK**: operates SLIK, the credit history system.
- **Dukcapil**: the civil registry that confirms e-KTP data.
- **Insurance company**: issues credit life insurance for each contract.
- **Notary**: signs the deed that binds the collateral.

## IT systems and infrastructure
- The **Loan Origination System** (LOS) handles registration, survey results, scoring, approvals and contracts. It contains a credit scoring module.
- The **Core Banking System** keeps savings accounts, disbursements and installment postings.
- The **Mobile Banking App** lets customers see loan status and pay installments.
- The **Teller Application** posts counter payments to the core banking system.
- An **ESB / API Gateway** connects the mobile app, the LOS and the core system. Separate connectors reach SLIK, Dukcapil and the insurance company, and a notification service sends SMS and app messages.
- Systems run on application servers with a database management system in the **primary data centre**; a **DR site** receives replicated data. Branch workstations (teller and customer service) reach both through the **bank WAN**.
