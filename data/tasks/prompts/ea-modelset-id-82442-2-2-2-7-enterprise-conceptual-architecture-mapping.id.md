Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 18 elemen dan 11 hubungan.
Judul: 2.2.2.7. Enterprise - Conceptual Architecture Mapping

Elemen:
E1. ApplicationComponent "Finance / Treasury"
E2. ApplicationComponent "Zoho"
E3. BusinessFunction "7. Enterprise"
E4. BusinessFunction "7.1. Investments" (di dalam E3)
E5. BusinessFunction "7.2. Human Resources" (di dalam E3)
E6. BusinessFunction "7.3. Regulatory Compliance" (di dalam E3)
E7. BusinessFunction "7.4. Information Management" (di dalam E3)
E8. BusinessFunction "7.5. Finance & Treasury" (di dalam E3)
E9. BusinessFunction "7.6. Integration Management" (di dalam E3)
E10. BusinessFunction "7.7. Enterprise Wide IT" (di dalam E3)
E11. BusinessFunction "7.8. Risk & Fraud Management" (di dalam E3)
E12. ApplicationComponent "CI/CD engine"
E13. ApplicationComponent "Mailing"
E14. ApplicationComponent "Code repository"
E15. ApplicationComponent "Gsuite"
E16. ApplicationComponent "Analytics"
E17. ApplicationComponent "HeyBlue Archive"
E18. Label "For the represented domain, this view describes how each reference business function is covered by a conceptual application"

Hubungan:
R1. Realization dari E16 ke E7
R2. Realization dari E16 ke E11
R3. Realization dari E17 ke E7
R4. Realization dari E1 ke E4
R5. Realization dari E1 ke E8
R6. Realization dari E13 ke E10
R7. Realization dari E14 ke E10
R8. Realization dari E12 ke E10
R9. Realization dari E15 ke E11
R10. Realization dari E15 ke E6
R11. Realization dari E2 ke E5
