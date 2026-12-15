Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 4 relationships.
Title: TOOP Value Network

Elements:
E1. BusinessRole "Deputy Data Subject"
E2. BusinessRole "Data Provider"
E3. BusinessRole "Data Consumer"
E4. BusinessFunction "Evidence Management" (inside E2)
E5. BusinessFunction "Cross-Border Procedure Provision" (inside E3)
E6. BusinessFunction "Cross-Border Evidence Provision" (inside E2)
E7. BusinessFunction "Data Register Management" (inside E2)
E8. BusinessFunction "Service Delivery" (inside E3)
E9. BusinessFunction "Evidence Notification" (inside E2)
E10. BusinessFunction "Cross-Border Event Processing" (inside E3)
E11. BusinessRole "DAE Governor"
E12. BusinessFunction "Data Governance" (inside E11)

Relationships:
R1. Flow from E6 to E12
R2. Flow from E9 to E10 "Data Notification"
R3. Flow from E1 to E4 "Evidence"
R4. Flow from E1 to E5 "Service Request"
