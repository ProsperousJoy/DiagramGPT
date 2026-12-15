Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 19 elements and 26 relationships.
Title: 2.1.12. Retail onboarding - Application Coverage

Elements:
E1. BusinessActor "Retail"
E2. BusinessProcess "Onboarding"
E3. BusinessProcess "Terms & Conditions acceptance" (inside E2)
E4. BusinessEvent "Terms & Conditions accepted" (inside E2)
E5. BusinessEvent "Ready for storefront creation"
E6. BusinessEvent "Retail registration accepted"
E7. BusinessProcess "Scoring account creation" (inside E2)
E8. BusinessEvent "Score account created" (inside E2)
E9. BusinessProcess "Mail registration acceptance" (inside E2)
E10. AndJunction "AND" (inside E2)
E11. AndJunction "AND" (inside E2)
E12. BusinessProcess "Retail validation & submission approval" (inside E2)
E13. BusinessEvent "Validated & submission approved" (inside E2)
E14. BusinessEvent "Onboarding dropped"
E15. ApplicationComponent "Mail Validator"
E16. ApplicationComponent "ID Validator"
E17. ApplicationComponent "HeyBlue Web"
E18. ApplicationComponent "HeyBlue Scoring"
E19. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Actors and the interactions with the processes and events - How each business process component is covered by the conceptual applications"

Relationships:
R1. Serving from E16 to E12
R2. Flow from E9 to E11
R3. Flow from E4 to E10
R4. Triggering from E7 to E8
R5. Triggering from E3 to E14 "not accepted"
R6. Triggering from E3 to E4
R7. Flow from E13 to E10
R8. Triggering from E13 to E1 "notification"
R9. Flow from E11 to E3
R10. Flow from E11 to E12
R11. Flow from E10 to E7
R12. Triggering from E8 to E5
R13. Triggering from E12 to E14 "not validated"
R14. Triggering from E12 to E13
R15. Serving from E17 to E7
R16. Serving from E17 to E3
R17. Serving from E17 to E9
R18. Serving from E17 to E12
R19. Triggering from E1 to E6
R20. Serving from E1 to E9
R21. Serving from E1 to E3
R22. Serving from E1 to E12
R23. Flow from E6 to E9
R24. Triggering from E5 to E1 "notification"
R25. Serving from E18 to E7
R26. Serving from E15 to E9
