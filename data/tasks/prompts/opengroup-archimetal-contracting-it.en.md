Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 14 relationships.
Title: Contracting_IT

Elements:
E1. BusinessProcess "Develop contract"
E2. BusinessProcess "Register customer" (inside E1)
E3. BusinessProcess "Evaluate credit risk" (inside E1)
E4. BusinessProcess "Define pricing policy" (inside E1)
E5. BusinessProcess "Accept proposal" (inside E1)
E6. BusinessProcess "Send to customer" (inside E1)
E7. BusinessEvent "Inquiry"
E8. ApplicationService "Contract printing service"
E9. ApplicationService "Customer administration service"
E10. ApplicationService "Customer credit analysis service"
E11. ApplicationService "Contract creating service"
E12. ApplicationComponent "Customer data management application"

Relationships:
R1. Triggering from E3 to E4
R2. Triggering from E5 to E6
R3. Triggering from E4 to E5
R4. Triggering from E2 to E3
R5. Triggering from E7 to E1
R6. Serving from E8 to E6
R7. Serving from E9 to E2
R8. Serving from E9 to E4
R9. Serving from E11 to E5
R10. Realization from E12 to E8
R11. Realization from E12 to E9
R12. Realization from E12 to E10
R13. Realization from E12 to E11
R14. Serving from E10 to E3
