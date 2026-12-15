Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 26 relationships.
Title: 2.3.1. Charity onboarding - Business Entities

Elements:
E1. BusinessObject "User"
E2. BusinessObject "Score"
E3. BusinessProcess "Onboarding"
E4. BusinessProcess "Terms & Conditions acceptance" (inside E3)
E5. BusinessEvent "Terms & Conditions accepted" (inside E3)
E6. BusinessProcess "Device enrollment" (inside E3)
E7. BusinessEvent "Charity registration accepted"
E8. BusinessProcess "Charity information submission" (inside E3)
E9. BusinessProcess "Mail registration acceptance" (inside E3)
E10. BusinessEvent "User registration approved" (inside E3)
E11. BusinessProcess "Scoring account creation" (inside E3)
E12. BusinessEvent "Score account created" (inside E3)
E13. BusinessEvent "Ready for donations"
E14. AndJunction "AND" (inside E3)
E15. AndJunction "AND" (inside E3)
E16. BusinessProcess "Charity validation & submission approval" (inside E3)
E17. BusinessEvent "Validated & submission approved" (inside E3)
E18. BusinessProcess "Device registration" (inside E3)
E19. BusinessEvent "Onboarding dropped"
E20. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Main business entities and the access relations with the process components affecting them"

Relationships:
R1. Triggering from E9 to E10
R2. Access with accessType=ReadWrite from E9 to E1 "R/W"
R3. Flow from E5 to E15
R4. Triggering from E11 to E12
R5. Access with accessType=ReadWrite from E11 to E1 "R/W"
R6. Access with accessType=Write from E11 to E2 "W"
R7. Triggering from E4 to E19 "not accepted"
R8. Triggering from E4 to E5
R9. Access with accessType=ReadWrite from E4 to E1 "R/W"
R10. Flow from E17 to E15
R11. Flow from E14 to E4
R12. Flow from E14 to E16
R13. Flow from E15 to E6
R14. Flow from E15 to E18
R15. Triggering from E12 to E13
R16. Triggering from E16 to E19 "not validated"
R17. Triggering from E16 to E17
R18. Access with accessType=ReadWrite from E16 to E1 "R/W"
R19. Flow from E8 to E9
R20. Access with accessType=Write from E8 to E1 "W"
R21. Flow from E10 to E14
R22. Flow from E6 to E18 "redirect to mobile"
R23. Access with accessType=ReadWrite from E6 to E1 "R/W"
R24. Flow from E18 to E11
R25. Access with accessType=ReadWrite from E18 to E1 "R/W"
R26. Flow from E7 to E8
