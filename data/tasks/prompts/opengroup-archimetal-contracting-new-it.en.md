Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 17 relationships.
Title: Contracting_new_IT

Elements:
E1. BusinessActor "DC Benelux"
E2. BusinessProcess "Develop contract"
E3. BusinessProcess "Register customer" (inside E2)
E4. BusinessProcess "Approve customer data" (inside E2)
E5. BusinessProcess "Evaluate credit risk" (inside E2)
E6. BusinessProcess "Define pricing policy" (inside E2)
E7. BusinessProcess "Accept proposal" (inside E2)
E8. BusinessProcess "Send to customer" (inside E2)
E9. BusinessEvent "Inquiry"
E10. ApplicationService "Customer administration service"
E11. ApplicationService "Customer credit analysis service"
E12. ApplicationService "Contract creating service"
E13. ApplicationService "Contract printing service"
E14. ApplicationComponent "CRM system"

Relationships:
R1. Triggering from E5 to E6
R2. Triggering from E7 to E8
R3. Triggering from E6 to E7
R4. Triggering from E3 to E4
R5. Triggering from E4 to E5
R6. Triggering from E9 to E2
R7. Realization from E14 to E10
R8. Realization from E14 to E11
R9. Realization from E14 to E12
R10. Realization from E14 to E13
R11. Serving from E10 to E3
R12. Serving from E10 to E4
R13. Serving from E10 to E6
R14. Serving from E11 to E5
R15. Serving from E12 to E7
R16. Serving from E13 to E8
R17. Assignment from E1 to E2
