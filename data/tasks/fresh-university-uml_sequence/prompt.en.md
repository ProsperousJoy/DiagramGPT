Universitas Cahaya Nusantara (UCN) takes online registrations and virtual account payments through its PMB portal. Create a UML sequence diagram of a registration from submission to the student number, showing the messages in order.

The participants are the actors "Applicant", "Admissions Staff", "Faculty Reviewer" and "Finance Officer", and the lifelines "PMB Portal", "Payment Gateway", "Bank", "SIAKAD" and "PDDikti".

The messages run in this order. (1) The "Applicant" sends "Submit registration" to "PMB Portal". (2) The portal sends "Request virtual account" to "Payment Gateway", which sends "Create virtual account" to the "Bank" (3). The bank replies "VA number" (4) to the gateway, which passes "VA number" (5) back to the portal. (6) The portal replies "Payment instructions" to the applicant. (7) The applicant asynchronously sends "Transfer fee" to the bank. (8) The bank sends "Payment notification" to the gateway, which sends "Payment confirmed" (9) to the portal. (10) The portal sends "Payment record" asynchronously to the "Finance Officer".

Then (11) "Admissions Staff" send "Verify document" to the portal, and (12) the portal sends "Review request" to "Faculty Reviewer". (13) The reviewer replies with "Enter score" to the portal. (14) The applicant sends "Re-register" to the portal, which sends "Create student record" (15) to "SIAKAD". SIAKAD replies "NIM" (16) to the portal, and finally (17) it sends "Report student data" asynchronously to "PDDikti".

The alternative fragment "payment confirmed" frames the payment exchange, and the loop fragment "each document" frames the document verification.
