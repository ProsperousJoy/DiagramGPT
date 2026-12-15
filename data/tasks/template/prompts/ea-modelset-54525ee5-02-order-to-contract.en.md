Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 25 elements and 23 relationships.
Title: 02. Order-to-contract

Elements:
E1. BusinessRole "Sales representative"
E2. BusinessRole "Credit specialist"
E3. BusinessRole "Manufacturing engineer"
E4. BusinessCollaboration "Business Collaboration"
E5. BusinessRole "Account manager" (inside E4)
E6. BusinessRole "Sales manager" (inside E4)
E7. BusinessRole "Customer representative"
E8. BusinessProcess "Evaluate customer credit"
E9. BusinessRole "Proposal specialist" (inside E4)
E10. BusinessRole "Production manager" (inside E4)
E11. BusinessProcess "Accept proposal"
E12. BusinessEvent "Contract in place"
E13. BusinessProcess "Develop approved proposal"
E14. BusinessEvent "New order received"
E15. BusinessProcess "Enter order"
E16. BusinessProcess "Plan order"
E17. AndJunction "Junction"
E18. AndJunction "Junction"
E19. BusinessProcess "Design" (inside E16)
E20. BusinessProcess "Price" (inside E16)
E21. BusinessObject "Contract"
E22. BusinessObject "Customer signature" (inside E21)
E23. BusinessProcess "Schedule" (inside E16)
E24. ApplicationService "CRM"
E25. ApplicationService "ERP"

Relationships:
R1. Triggering from E14 to E15
R2. Triggering from E15 to E18
R3. Triggering from E8 to E17
R4. Triggering from E18 to E8
R5. Triggering from E18 to E16
R6. Triggering from E16 to E17
R7. Flow from E19 to E20
R8. Flow from E19 to E23
R9. Flow from E23 to E20
R10. Triggering from E13 to E11
R11. Access with accessType=Write from E13 to E21
R12. Access with accessType=Read from E11 to E21
R13. Access with accessType=Write from E11 to E22
R14. Triggering from E11 to E12
R15. Triggering from E17 to E13
R16. Serving from E24 to E15
R17. Serving from E25 to E24
R18. Serving from E25 to E16
R19. Assignment from E1 to E15
R20. Assignment from E3 to E16
R21. Assignment from E7 to E11
R22. Assignment from E4 to E13
R23. Assignment from E2 to E8
