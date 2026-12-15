Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 17 relationships.
Title: Application Usage Diagram

Elements:
E1. BusinessProcess "Handle Claim"
E2. BusinessProcess "Capture Information" (inside E1)
E3. BusinessProcess "Notify Additional Stakeholders" (inside E1)
E4. BusinessProcess "Validate" (inside E1)
E5. BusinessProcess "Investigate" (inside E1)
E6. BusinessProcess "Pay" (inside E1)
E7. ApplicationService "Scanning"
E8. ApplicationService "Customer Administration"
E9. ApplicationService "Claims Administration"
E10. ApplicationService "Printing"
E11. ApplicationService "Payment"
E12. ApplicationComponent "Document Management System"
E13. ApplicationComponent "General CRM System"
E14. ApplicationComponent "Home & Away Policy Administration"
E15. ApplicationComponent "Home & Away Financial Application"

Relationships:
R1. Triggering from E2 to E3
R2. Triggering from E3 to E4
R3. Triggering from E4 to E5
R4. Triggering from E5 to E6
R5. Serving from E7 to E2
R6. Serving from E8 to E2
R7. Serving from E9 to E3
R8. Serving from E9 to E4
R9. Serving from E9 to E5
R10. Serving from E10 to E4
R11. Serving from E10 to E6
R12. Serving from E11 to E6
R13. Realization from E12 to E7
R14. Realization from E12 to E10
R15. Realization from E13 to E8
R16. Realization from E15 to E11
R17. Realization from E14 to E9
