Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 28 hubungan.
Judul: Component interface usage

Elemen:
E1. ApplicationComponent "Data Consumer System"
E2. ApplicationComponent "Semantic Service"
E3. ApplicationComponent "Data Provider System"
E4. ApplicationInterface "SSi"
E5. ApplicationComponent "TOOP Connector"
E6. ApplicationComponent "TOOP Connector"
E7. ApplicationInterface "REST query"
E8. ApplicationComponent "TOOP Directory"
E9. ApplicationInterface "SMP backend interface (copy)"
E10. ApplicationInterface "SMP REST binding (copy)"
E11. ApplicationInterface "SMP REST binding"
E12. ApplicationInterface "SMP backend interface"
E13. ApplicationComponent "SMP (DC)"
E14. ApplicationComponent "SMP (DP)"
E15. ApplicationInterface "SMP registration interface"
E16. ApplicationInterface "Gateway back-end interface"
E17. ApplicationInterface "Gateway back-end interface (copy)"
E18. ApplicationComponent "BDXL"
E19. ApplicationComponent "AS Access Point (DC)"
E20. ApplicationInterface "AS4"
E21. ApplicationComponent "AS Access Point (DP)"
E22. ApplicationInterface "AS4"

Hubungan:
R1. Aggregation dari E1 ke E5
R2. Composition dari E3 ke E6
R3. Composition dari E13 ke E10
R4. Composition dari E13 ke E9
R5. Composition dari E14 ke E11
R6. Composition dari E14 ke E12
R7. Composition dari E8 ke E7
R8. Composition dari E19 ke E22
R9. Composition dari E19 ke E16
R10. Composition dari E21 ke E20
R11. Composition dari E21 ke E17
R12. Composition dari E2 ke E4
R13. Composition dari E18 ke E15
R14. Serving dari E22 ke E21
R15. Serving dari E20 ke E19
R16. Serving dari E16 ke E5
R17. Serving dari E15 ke E14
R18. Serving dari E15 ke E13
R19. Serving dari E11 ke E8
R20. Serving dari E11 ke E5
R21. Serving dari E10 ke E8
R22. Serving dari E10 ke E6
R23. Serving dari E7 ke E5
R24. Serving dari E12 ke E6
R25. Serving dari E9 ke E5
R26. Serving dari E17 ke E6
R27. Serving dari E4 ke E6
R28. Serving dari E4 ke E5
