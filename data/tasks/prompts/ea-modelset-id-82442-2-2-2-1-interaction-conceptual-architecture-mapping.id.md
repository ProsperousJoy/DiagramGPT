Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 24 hubungan.
Judul: 2.2.2.1. Interaction - Conceptual Architecture Mapping

Elemen:
E1. ApplicationComponent "HeyBlue Social Media"
E2. ApplicationComponent "HeyBlue BFF Mobile"
E3. ApplicationComponent "HeyBlue BFF Web"
E4. ApplicationComponent "HeyBlue User Service"
E5. BusinessFunction "1. Interaction"
E6. BusinessFunction "1.1. Sharing" (di dalam E5)
E7. BusinessFunction "1.2. Messaging" (di dalam E5)
E8. BusinessFunction "1.3. Collaboration" (di dalam E5)
E9. BusinessFunction "1.4. Connection" (di dalam E5)
E10. ApplicationComponent "HeyBlue Mobile"
E11. ApplicationComponent "HeyBlue Web"
E12. ApplicationComponent "HeyBlue Tracking & Notification"
E13. ApplicationComponent "HeyBlue Business Rules"
E14. Label "For the represented domain, this view describes how each reference business function is covered by a conceptual application"

Hubungan:
R1. Realization dari E12 ke E9
R2. Realization dari E12 ke E7
R3. Realization dari E10 ke E7
R4. Realization dari E10 ke E6
R5. Realization dari E10 ke E8
R6. Realization dari E10 ke E9
R7. Realization dari E11 ke E6
R8. Realization dari E11 ke E7
R9. Realization dari E11 ke E8
R10. Realization dari E11 ke E9
R11. Realization dari E2 ke E6
R12. Realization dari E2 ke E8
R13. Realization dari E2 ke E9
R14. Realization dari E3 ke E6
R15. Realization dari E3 ke E7
R16. Realization dari E3 ke E8
R17. Realization dari E3 ke E9
R18. Realization dari E1 ke E6
R19. Realization dari E1 ke E8
R20. Realization dari E13 ke E9
R21. Realization dari E13 ke E8
R22. Realization dari E13 ke E7
R23. Realization dari E13 ke E6
R24. Realization dari E4 ke E9
