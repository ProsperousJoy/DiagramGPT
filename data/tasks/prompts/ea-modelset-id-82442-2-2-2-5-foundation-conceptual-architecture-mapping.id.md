Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 18 elemen dan 11 hubungan.
Judul: 2.2.2.5. Foundation - Conceptual Architecture Mapping

Elemen:
E1. ApplicationComponent "API Gateway"
E2. ApplicationComponent "HeyBlue Mobile"
E3. ApplicationComponent "HeyBlue Web"
E4. ApplicationComponent "HeyBlue Content Manager"
E5. ApplicationComponent "Analytics"
E6. BusinessFunction "5. Foundation"
E7. BusinessFunction "5.1. APIs" (di dalam E6)
E8. BusinessFunction "5.2. Widgets" (di dalam E6)
E9. BusinessFunction "5.3. Analytics" (di dalam E6)
E10. ApplicationComponent "HeyBlue Archive"
E11. BusinessFunction "5.4. Notifications" (di dalam E6)
E12. BusinessFunction "5.5. Authentication & Authorization" (di dalam E6)
E13. BusinessFunction "5.6. Content" (di dalam E6)
E14. BusinessFunction "5.7. Privacy and Security" (di dalam E6)
E15. ApplicationComponent "HeyBlue Tracking & Notification"
E16. ApplicationComponent "Identity Manager"
E17. ApplicationComponent "Mail Validator"
E18. Label "For the represented domain, this view describes how each reference business function is covered by a conceptual application"

Hubungan:
R1. Realization dari E1 ke E7
R2. Realization dari E2 ke E8
R3. Realization dari E3 ke E8
R4. Realization dari E4 ke E8
R5. Realization dari E4 ke E13
R6. Realization dari E5 ke E9
R7. Realization dari E10 ke E9
R8. Realization dari E16 ke E12
R9. Realization dari E16 ke E14
R10. Realization dari E17 ke E14
R11. Realization dari E15 ke E11
