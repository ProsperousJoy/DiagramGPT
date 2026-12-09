Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 19 elemen dan 31 hubungan.
Judul: 2.2.2.2. User - Conceptual Architecture Mapping

Elemen:
E1. ApplicationComponent "HeyBlue Web"
E2. ApplicationComponent "HeyBlue BFF Mobile"
E3. ApplicationComponent "HeyBlue BFF Web"
E4. ApplicationComponent "HeyBlue Mobile"
E5. ApplicationComponent "HeyBlue User Catalog"
E6. BusinessFunction "2. User"
E7. BusinessFunction "2.1. Identity" (di dalam E6)
E8. BusinessFunction "2.2. Addressing" (di dalam E6)
E9. BusinessFunction "2.3. Social Graph" (di dalam E6)
E10. BusinessFunction "2.4. Profile" (di dalam E6)
E11. ApplicationComponent "HeyBlue Onboarding Service"
E12. ApplicationComponent "Device Registrator"
E13. ApplicationComponent "ID Validator"
E14. ApplicationComponent "HeyBlue User Service"
E15. ApplicationComponent "HeyBlue Business Rules"
E16. ApplicationComponent "HeyBlue Social Media"
E17. ApplicationComponent "Identity Manager"
E18. ApplicationComponent "Mail Validator"
E19. Label "For the represented domain, this view describes how each reference business function is covered by a conceptual application"

Hubungan:
R1. Realization dari E12 ke E7
R2. Realization dari E13 ke E7
R3. Realization dari E17 ke E7
R4. Realization dari E18 ke E8
R5. Realization dari E5 ke E7
R6. Realization dari E14 ke E9
R7. Realization dari E14 ke E10
R8. Realization dari E14 ke E8
R9. Realization dari E11 ke E7
R10. Realization dari E11 ke E8
R11. Realization dari E15 ke E10
R12. Realization dari E15 ke E9
R13. Realization dari E15 ke E8
R14. Realization dari E15 ke E7
R15. Realization dari E2 ke E10
R16. Realization dari E2 ke E9
R17. Realization dari E2 ke E8
R18. Realization dari E2 ke E7
R19. Realization dari E3 ke E8
R20. Realization dari E3 ke E10
R21. Realization dari E3 ke E9
R22. Realization dari E3 ke E7
R23. Realization dari E4 ke E10
R24. Realization dari E4 ke E9
R25. Realization dari E4 ke E8
R26. Realization dari E4 ke E7
R27. Realization dari E1 ke E7
R28. Realization dari E1 ke E8
R29. Realization dari E1 ke E9
R30. Realization dari E1 ke E10
R31. Realization dari E16 ke E10
