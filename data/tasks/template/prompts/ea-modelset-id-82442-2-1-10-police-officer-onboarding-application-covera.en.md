Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 25 elements and 40 relationships.
Title: 2.1.10. Police Officer onboarding - Application Coverage

Elements:
E1. BusinessActor "Police Officer"
E2. BusinessProcess "Onboarding"
E3. BusinessProcess "Terms & Conditions acceptance" (inside E2)
E4. BusinessEvent "Terms & Conditions accepted" (inside E2)
E5. BusinessProcess "Device enrollment" (inside E2)
E6. BusinessEvent "Ready for interactions"
E7. BusinessEvent "Police Officer registration accepted"
E8. BusinessProcess "Scoring account creation" (inside E2)
E9. BusinessEvent "Score account created" (inside E2)
E10. BusinessProcess "Personal & Police Information submission" (inside E2)
E11. BusinessProcess "Mail registration acceptance" (inside E2)
E12. BusinessEvent "User registration approved" (inside E2)
E13. AndJunction "AND" (inside E2)
E14. AndJunction "AND" (inside E2)
E15. BusinessProcess "Police validation & submission approval" (inside E2)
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
R3. Serving from E20 to E8
R4. Serving from E20 to E15
R5. Serving from E20 to E17
R6. Serving from E20 to E10
R7. Triggering from E6 to E1 "notification"
R8. Serving from E1 to E3
R9. Triggering from E1 to E7
R10. Serving from E1 to E11
R11. Serving from E1 to E15
R12. Serving from E21 to E15
R13. Triggering from E11 to E12
R14. Flow from E4 to E14
R15. Triggering from E8 to E9
R16. Triggering from E3 to E4
R17. Triggering from E3 to E18 "not accepted"
R18. Flow from E16 to E14
R19. Triggering from E16 to E1 "notification"
R20. Flow from E13 to E3
R21. Flow from E13 to E15
R22. Flow from E14 to E5
R23. Flow from E14 to E17
R24. Triggering from E9 to E6
R25. Triggering from E15 to E16
R26. Triggering from E15 to E18 "not validated"
R27. Flow from E10 to E11
R28. Flow from E12 to E13
R29. Flow from E5 to E17 "redirect to mobile"
R30. Flow from E17 to E8
R31. Flow from E7 to E10
R32. Serving from E22 to E11
R33. Serving from E22 to E8
R34. Serving from E22 to E3
R35. Serving from E22 to E15
R36. Serving from E22 to E5
R37. Serving from E22 to E10
R38. Serving from E19 to E11
R39. Serving from E23 to E17
R40. Serving from E24 to E8
