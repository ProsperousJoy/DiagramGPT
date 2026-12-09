Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 25 elements and 23 relationships.
Title: 02. Order-to-contract

Elements:
E1. BusinessRole "Sales representative"
E2. BusinessRole "Credit specialist"
E3. BusinessRole "Manufacturing engineer"
E4. BusinessCollaboration (no label)
E5. BusinessRole "Account manager" (inside E4)
E6. BusinessRole "Sales manager" (inside E4)
E7. BusinessRole "Proposal specialist" (inside E4)
E8. BusinessRole "Production manager" (inside E4)
E9. BusinessProcess "Evaluate customer credit"
E10. BusinessRole "Customer representative"
E11. BusinessEvent "New order received"
E12. BusinessProcess "Enter order"
E13. BusinessProcess "Develop approved proposal"
E14. BusinessProcess "Accept proposal"
E15. BusinessEvent "Contract in place"
E16. BusinessProcess "Plan order"
E17. AndJunction (no label)
E18. AndJunction (no label)
E19. BusinessProcess "Design" (inside E16)
E20. BusinessProcess "Price" (inside E16)
E21. BusinessObject "Contract"
E22. BusinessObject "Customer signature" (inside E21)
E23. BusinessProcess "Schedule" (inside E16)
E24. ApplicationService "CRM"
E25. ApplicationService "ERP"

Relationships:
R1. Triggering from E11 to E12
R2. Triggering from E12 to E17
R3. Triggering from E13 to E14
R4. Access with accessType=Write from E13 to E21
R5. Triggering from E14 to E15
R6. Access with accessType=Read from E14 to E21
R7. Access with accessType=Write from E14 to E22
R8. Triggering from E17 to E9
R9. Triggering from E17 to E16
R10. Triggering from E18 to E13
R11. Serving from E25 to E16
R12. Serving from E25 to E24
R13. Serving from E24 to E12
R14. Triggering from E9 to E18
R15. Triggering from E16 to E18
R16. Flow from E19 to E20
R17. Flow from E19 to E23
R18. Flow from E23 to E20
R19. Assignment from E1 to E12
R20. Assignment from E3 to E16
R21. Assignment from E10 to E14
R22. Assignment from E4 to E13
R23. Assignment from E2 to E9
