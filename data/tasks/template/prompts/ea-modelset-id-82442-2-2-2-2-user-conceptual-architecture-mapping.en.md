Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 19 elements and 31 relationships.
Title: 2.2.2.2. User - Conceptual Architecture Mapping

Elements:
E1. ApplicationComponent "HeyBlue Web"
E2. ApplicationComponent "HeyBlue BFF Mobile"
E3. ApplicationComponent "HeyBlue BFF Web"
E4. ApplicationComponent "HeyBlue Mobile"
E5. ApplicationComponent "HeyBlue User Catalog"
E6. BusinessFunction "2. User"
E7. BusinessFunction "2.1. Identity" (inside E6)
E8. BusinessFunction "2.2. Addressing" (inside E6)
E9. BusinessFunction "2.3. Social Graph" (inside E6)
E10. BusinessFunction "2.4. Profile" (inside E6)
E11. ApplicationComponent "HeyBlue Onboarding Service"
E12. ApplicationComponent "Device Registrator"
E13. ApplicationComponent "ID Validator"
E14. ApplicationComponent "HeyBlue User Service"
E15. ApplicationComponent "HeyBlue Business Rules"
E16. ApplicationComponent "HeyBlue Social Media"
E17. ApplicationComponent "Identity Manager"
E18. ApplicationComponent "Mail Validator"
E19. Label "For the represented domain, this view describes how each reference business function is covered by a conceptual application"

Relationships:
R1. Realization from E12 to E7
R2. Realization from E13 to E7
R3. Realization from E17 to E7
R4. Realization from E18 to E8
R5. Realization from E5 to E7
R6. Realization from E14 to E9
R7. Realization from E14 to E10
R8. Realization from E14 to E8
R9. Realization from E11 to E7
R10. Realization from E11 to E8
R11. Realization from E15 to E10
R12. Realization from E15 to E9
R13. Realization from E15 to E8
R14. Realization from E15 to E7
R15. Realization from E2 to E10
R16. Realization from E2 to E9
R17. Realization from E2 to E8
R18. Realization from E2 to E7
R19. Realization from E3 to E8
R20. Realization from E3 to E10
R21. Realization from E3 to E9
R22. Realization from E3 to E7
R23. Realization from E4 to E10
R24. Realization from E4 to E9
R25. Realization from E4 to E8
R26. Realization from E4 to E7
R27. Realization from E1 to E7
R28. Realization from E1 to E8
R29. Realization from E1 to E9
R30. Realization from E1 to E10
R31. Realization from E16 to E10
