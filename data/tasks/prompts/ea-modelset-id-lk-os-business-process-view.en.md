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
R1. Access with accessType=Write from E7 to E9
R2. Access with accessType=Write from E6 to E2
R3. Triggering from E6 to E7
R4. Access with accessType=Write from E4 to E2
R5. Access with accessType=Write from E4 to E9
R6. Triggering from E4 to E5
R7. Access with accessType=Read from E5 to E9
R8. Access with accessType=Read from E5 to E2
R9. Access with accessType=Write from E5 to E10
R10. Triggering from E5 to E6
R11. Triggering from E13 to E14
R12. Triggering from E14 to E15
R13. Assignment from E16 to E13
R14. Aggregation from E16 to E17
R15. Aggregation from E16 to E18
R16. Aggregation from E16 to E19
R17. Triggering from E12 to E13
R18. Assignment from E17 to E14
R19. Assignment from E20 to E15
R20. Aggregation from E20 to E19
R21. Aggregation from E20 to E17
R22. Aggregation from E20 to E18
R23. Triggering from E19 to E12
R24. Triggering from E8 to E4
R25. Realization from E1 to E2
