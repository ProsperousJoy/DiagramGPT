Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 34 relationships.
Title: 2.1.9. Municipality onboarding - Application Coverage

Elements:
E1. BusinessActor "Municipality"
E2. BusinessProcess "Onboarding"
E3. BusinessProcess "Terms & Conditions acceptance" (inside E2)
E4. BusinessEvent "Terms & Conditions accepted" (inside E2)
E5. BusinessEvent "Municipality registration accepted"
E6. BusinessEvent "Ready for storefront creation"
E7. BusinessProcess "Municipality information submission" (inside E2)
E8. BusinessProcess "Mail registration acceptance" (inside E2)
E9. BusinessEvent "User registration approved" (inside E2)
E10. BusinessProcess "Scoring account creation" (inside E2)
E11. BusinessEvent "Score account created" (inside E2)
E12. AndJunction "AND" (inside E2)
E13. AndJunction "AND" (inside E2)
E14. BusinessProcess "Municipality validation & submission approval" (inside E2)
E15. BusinessEvent "Validated & submission approved" (inside E2)
E16. BusinessEvent "Onboarding dropped"
E17. ApplicationComponent "Mail Validator"
E18. ApplicationComponent "HeyBlue Mobile"
E19. ApplicationComponent "ID Validator"
E20. ApplicationComponent "HeyBlue Web"
E21. ApplicationComponent "HeyBlue Scoring"
E22. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Actors and the interactions with the processes and events - How each business process component is covered by the conceptual applications"

Relationships:
R1. Serving from E18 to E8
R2. Serving from E18 to E3
R3. Serving from E18 to E10
R4. Serving from E18 to E7
R5. Serving from E18 to E14
R6. Serving from E19 to E14
R7. Triggering from E8 to E9
R8. Flow from E4 to E13
R9. Triggering from E10 to E11
R10. Triggering from E3 to E16 "not accepted"
R11. Triggering from E3 to E4
R12. Triggering from E15 to E1 "notifications"
R13. Flow from E15 to E13
R14. Flow from E12 to E3
R15. Flow from E12 to E14
R16. Flow from E13 to E10
R17. Triggering from E11 to E6
R18. Flow from E9 to E12
R19. Flow from E7 to E8
R20. Triggering from E14 to E15
R21. Triggering from E14 to E16 "not validated"
R22. Serving from E20 to E10
R23. Serving from E20 to E3
R24. Serving from E20 to E8
R25. Serving from E20 to E7
R26. Serving from E20 to E14
R27. Serving from E17 to E8
R28. Serving from E1 to E3
R29. Serving from E1 to E8
R30. Triggering from E1 to E5
R31. Serving from E1 to E14
R32. Flow from E5 to E7
R33. Serving from E21 to E10
R34. Triggering from E6 to E1 "notifications"
