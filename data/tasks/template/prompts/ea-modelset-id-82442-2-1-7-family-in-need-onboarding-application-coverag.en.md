Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 25 elements and 40 relationships.
Title: 2.1.7. Family in need onboarding - Application Coverage

Elements:
E1. BusinessActor "Family in need"
E2. BusinessProcess "Onboarding"
E3. BusinessProcess "Terms & Conditions acceptance" (inside E2)
E4. BusinessEvent "Terms & Conditions accepted" (inside E2)
E5. BusinessProcess "Device enrollment" (inside E2)
E6. BusinessEvent "Family in need registration accepted"
E7. BusinessProcess "Scoring account creation" (inside E2)
E8. BusinessEvent "Score account created" (inside E2)
E9. BusinessEvent "Ready for donations"
E10. BusinessProcess "Family in need information submission" (inside E2)
E11. BusinessProcess "Mail registration acceptance" (inside E2)
E12. BusinessEvent "User registration approved" (inside E2)
E13. AndJunction "AND" (inside E2)
E14. AndJunction "AND" (inside E2)
E15. BusinessProcess "Family in need validation & submission approval" (inside E2)
E16. BusinessEvent "Validated & submission approved" (inside E2)
E17. BusinessProcess "Device registration" (inside E2)
E18. BusinessEvent "Onboarding dropped"
E19. ApplicationComponent "Mail Validator"
E20. ApplicationComponent "HeyBlue Mobile"
E21. ApplicationComponent "ID Validator"
E22. ApplicationComponent "HeyBlue Web"
E23. ApplicationComponent "Device Registrator"
E24. ApplicationComponent "HeyBlue Scoring"
E25. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Actors and the interactions with the processes and events - How each business process component is covered by the conceptual applications"

Relationships:
R1. Serving from E20 to E11
R2. Serving from E20 to E3
R3. Serving from E20 to E7
R4. Serving from E20 to E15
R5. Serving from E20 to E17
R6. Serving from E20 to E10
R7. Serving from E21 to E15
R8. Triggering from E11 to E12
R9. Flow from E4 to E14
R10. Triggering from E7 to E8
R11. Triggering from E3 to E18 "not accepted"
R12. Triggering from E3 to E4
R13. Flow from E16 to E14
R14. Triggering from E16 to E1 "notification"
R15. Flow from E13 to E3
R16. Flow from E13 to E15
R17. Flow from E14 to E5
R18. Flow from E14 to E17
R19. Triggering from E8 to E9
R20. Triggering from E15 to E16
R21. Triggering from E15 to E18 "not validated"
R22. Flow from E12 to E13
R23. Flow from E10 to E11
R24. Flow from E5 to E17 "redirect to mobile"
R25. Flow from E17 to E7
R26. Serving from E1 to E3
R27. Serving from E1 to E11
R28. Triggering from E1 to E6
R29. Serving from E1 to E15
R30. Triggering from E9 to E1 "notification"
R31. Flow from E6 to E10
R32. Serving from E22 to E7
R33. Serving from E22 to E3
R34. Serving from E22 to E11
R35. Serving from E22 to E15
R36. Serving from E22 to E5
R37. Serving from E22 to E10
R38. Serving from E23 to E17
R39. Serving from E19 to E11
R40. Serving from E24 to E7
