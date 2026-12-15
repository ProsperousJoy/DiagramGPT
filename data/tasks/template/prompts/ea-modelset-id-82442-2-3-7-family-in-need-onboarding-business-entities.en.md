Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 26 relationships.
Title: 2.3.7. Family in need onboarding - Business Entities

Elements:
E1. BusinessObject "User"
E2. BusinessObject "Score"
E3. BusinessProcess "Onboarding"
E4. BusinessProcess "Terms & Conditions acceptance" (inside E3)
E5. BusinessEvent "Terms & Conditions accepted" (inside E3)
E6. BusinessProcess "Device enrollment" (inside E3)
E7. BusinessEvent "Family in need registration accepted"
E8. BusinessProcess "Scoring account creation" (inside E3)
E9. BusinessEvent "Score account created" (inside E3)
E10. BusinessEvent "Ready for donations"
E11. BusinessProcess "Family in need information submission" (inside E3)
E12. BusinessProcess "Mail registration acceptance" (inside E3)
E13. BusinessEvent "User registration approved" (inside E3)
E14. AndJunction "AND" (inside E3)
E15. AndJunction "AND" (inside E3)
E16. BusinessProcess "Family in need validation & submission approval" (inside E3)
E17. BusinessEvent "Validated & submission approved" (inside E3)
E18. BusinessProcess "Device registration" (inside E3)
E19. BusinessEvent "Onboarding dropped"
E20. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Main business entities and the access relations with the process components affecting them"

Relationships:
R1. Triggering from E12 to E13
R2. Access with accessType=ReadWrite from E12 to E1 "R/W"
R3. Flow from E5 to E15
R4. Triggering from E8 to E9
R5. Access with accessType=ReadWrite from E8 to E1 "R/W"
R6. Access with accessType=Write from E8 to E2 "W"
R7. Triggering from E4 to E19 "not accepted"
R8. Triggering from E4 to E5
R9. Access with accessType=ReadWrite from E4 to E1 "R/W"
R10. Flow from E17 to E15
R11. Flow from E14 to E4
R12. Flow from E14 to E16
R13. Flow from E15 to E6
R14. Flow from E15 to E18
R15. Triggering from E9 to E10
R16. Triggering from E16 to E17
R17. Triggering from E16 to E19 "not validated"
R18. Access with accessType=ReadWrite from E16 to E1 "R/W"
R19. Flow from E13 to E14
R20. Flow from E11 to E12
R21. Access with accessType=Write from E11 to E1 "W"
R22. Flow from E6 to E18 "redirect to mobile"
R23. Access with accessType=ReadWrite from E6 to E1 "R/W"
R24. Flow from E18 to E8
R25. Access with accessType=ReadWrite from E18 to E1 "R/W"
R26. Flow from E7 to E11
