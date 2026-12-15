Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 9 relationships.
Title: Value Network

Elements:
E1. BusinessRole "Deputy Data Subject"
E2. BusinessRole "Data Provider"
E3. BusinessRole "Data Consumer"
E4. BusinessFunction "Evidence Management" (inside E2)
E5. BusinessFunction "Cross-Border Procedure Provision" (inside E3)
E6. BusinessFunction "Cross-Border Evidence Provision" (inside E2)
E7. BusinessFunction "Cross-Border Evidence Access" (inside E3)
E8. BusinessFunction "Data Register Management" (inside E2)
E9. BusinessFunction "Service Delivery" (inside E3)
E10. BusinessFunction "Evidence Notification" (inside E2)
E11. BusinessFunction "Cross-Border Event Processing" (inside E3)
E12. BusinessRole "DAE Governor"
E13. BusinessFunction "Data Governance" (inside E12)

Relationships:
R1. Flow from E7 to E13
R2. Flow from E7 to E9
R3. Flow from E7 to E6 "Evidence Request"
R4. Flow from E5 to E7
R5. Flow from E6 to E13
R6. Flow from E6 to E7 "Evidence"
R7. Flow from E10 to E11 "Data Notification"
R8. Flow from E1 to E5 "Service Request"
R9. Flow from E1 to E4 "Evidence"
