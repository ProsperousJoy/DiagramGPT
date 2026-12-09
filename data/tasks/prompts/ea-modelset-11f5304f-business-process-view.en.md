Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 25 relationships.
Title: Business Process View

Elements:
E1. Representation "Claim Form"
E2. BusinessObject "Damage Claim"
E3. BusinessProcess "Handle Claim"
E4. BusinessProcess "Register" (inside E3)
E5. BusinessProcess "Accept" (inside E3)
E6. BusinessProcess "Valuate" (inside E3)
E7. BusinessProcess "Pay" (inside E3)
E8. BusinessEvent "Damage Occured"
E9. BusinessObject "Customer File"
E10. BusinessObject "Insurance Policy"
E11. BusinessProcess "Close Contract"
E12. BusinessEvent "Request for Insurance"
E13. BusinessInteraction "Formalise Request" (inside E11)
E14. BusinessProcess "Create Contract" (inside E11)
E15. BusinessInteraction "Check and Sign Contract" (inside E11)
E16. BusinessCollaboration "Negotiation"
E17. BusinessRole "Insurer"
E18. BusinessRole "Intermediary"
E19. BusinessRole "Customer"
E20. BusinessCollaboration "Contracting"

Relationships:
R1. Triggering from E19 to E12
R2. Triggering from E8 to E4
R3. Aggregation from E20 to E17
R4. Aggregation from E20 to E18
R5. Aggregation from E20 to E19
R6. Assignment from E20 to E15
R7. Access with accessType=Read from E5 to E9 "read"
R8. Access with accessType=Read from E5 to E2 "read"
R9. Access with accessType=Write from E5 to E10 "read"
R10. Triggering from E5 to E6
R11. Access with accessType=Write from E4 to E9 "create/ update"
R12. Triggering from E4 to E5
R13. Access with accessType=Write from E4 to E2 "create/ update"
R14. Access with accessType=Write from E6 to E2 "crud"
R15. Triggering from E6 to E7
R16. Access with accessType=Write from E7 to E9 "update"
R17. Assignment from E17 to E14
R18. Triggering from E12 to E13
R19. Realization from E1 to E2
R20. Triggering from E14 to E15
R21. Triggering from E13 to E14
R22. Aggregation from E16 to E19
R23. Assignment from E16 to E13
R24. Aggregation from E16 to E18
R25. Aggregation from E16 to E17
