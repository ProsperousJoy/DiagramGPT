Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 18 elements and 21 relationships.
Title: 2.3.9. Municipality onboarding - Business Entities

Elements:
E1. BusinessObject "User"
E2. BusinessObject "Score"
E3. BusinessProcess "Onboarding"
E4. BusinessProcess "Terms & Conditions acceptance" (inside E3)
E5. BusinessEvent "Terms & Conditions accepted" (inside E3)
E6. BusinessEvent "Municipality registration accepted"
E7. BusinessEvent "Ready for storefront creation"
E8. BusinessProcess "Municipality information submission" (inside E3)
E9. BusinessProcess "Mail registration acceptance" (inside E3)
E10. BusinessEvent "User registration approved" (inside E3)
E11. BusinessProcess "Scoring account creation" (inside E3)
E12. BusinessEvent "Score account created" (inside E3)
E13. AndJunction "AND" (inside E3)
E14. AndJunction "AND" (inside E3)
E15. BusinessProcess "Municipality validation & submission approval" (inside E3)
E16. BusinessEvent "Validated & submission approved" (inside E3)
E17. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Main business entities and the access relations with the process components affecting them"
E18. BusinessEvent "Onboarding dropped"

Relationships:
R1. Triggering from E9 to E10
R2. Access with accessType=ReadWrite from E9 to E1 "R/W"
R3. Flow from E5 to E14
R4. Triggering from E11 to E12
R5. Access with accessType=Write from E11 to E2 "W"
R6. Access with accessType=ReadWrite from E11 to E1 "R/W"
R7. Triggering from E4 to E18 "not accepted"
R8. Triggering from E4 to E5
R9. Access with accessType=ReadWrite from E4 to E1 "R/W"
R10. Flow from E16 to E14
R11. Flow from E13 to E4
R12. Flow from E13 to E15
R13. Flow from E14 to E11
R14. Triggering from E12 to E7
R15. Flow from E10 to E13
R16. Flow from E8 to E9
R17. Access with accessType=Write from E8 to E1 "W"
R18. Triggering from E15 to E16
R19. Triggering from E15 to E18 "not validated"
R20. Access with accessType=Write from E15 to E1 "W"
R21. Flow from E6 to E8
