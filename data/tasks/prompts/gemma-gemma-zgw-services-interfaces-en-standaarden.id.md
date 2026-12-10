Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 26 elemen dan 35 hubungan.
Judul: ZGW services, interfaces en standaarden

Elemen:
E1. ApplicationInterface "Documenten API"
E2. ApplicationService "Zaakgericht werken"
E3. ApplicationService "Toegangsbeveiliging"
E4. ApplicationInterface "Autorisaties API"
E5. Constraint "Documenten API-standaard"
E6. Constraint "Autorisaties API-standaard"
E7. ApplicationInterface "Catalogi API"
E8. Constraint "Catalogi API-standaard"
E9. ApplicationService "Notificering"
E10. ApplicationInterface "Notificaties API (aanbieden, routeren, abonneren)"
E11. Constraint "Notificaties API-standaard (aanbieden, routeren, abonneren)"
E12. ApplicationInterface "Besluiten API"
E13. Constraint "Besluiten API-standaard"
E14. ApplicationInterface "Notificaties API (ontvangen)"
E15. Constraint "Notificaties API-standaard (ontvangen)"
E16. ApplicationInterface "Zaken API"
E17. Constraint "Zaken API-standaard"
E18. Grouping "Zaakgericht werken API-standaarden - standaardversies in ontwikkeling"
E19. ApplicationInterface "Contactmomenten API"
E20. ApplicationInterface "Verzoeken API" (di dalam E18)
E21. Constraint "Contactmomenten API-standaard"
E22. Constraint "Verzoeken API-standaard" (di dalam E18)
E23. ApplicationInterface "Selectielijst API"
E24. ApplicationInterface "Klanten API" (di dalam E18)
E25. Constraint "Selectielijst API-standaard"
E26. Constraint "Klanten API-standaard" (di dalam E18)

Hubungan:
R1. Realization dari E20 ke E22
R2. Assignment dari E20 ke E2
R3. Realization dari E24 ke E26
R4. Assignment dari E24 ke E2
R5. Realization dari E2 ke E26
R6. Realization dari E2 ke E22
R7. Realization dari E2 ke E25
R8. Realization dari E2 ke E13
R9. Realization dari E2 ke E17
R10. Realization dari E2 ke E21
R11. Realization dari E2 ke E8
R12. Realization dari E2 ke E5
R13. Realization dari E7 ke E8
R14. Assignment dari E7 ke E2
R15. Realization dari E23 ke E25
R16. Assignment dari E23 ke E2
R17. Realization dari E10 ke E11
R18. Assignment dari E10 ke E9
R19. Realization dari E12 ke E13
R20. Assignment dari E12 ke E2
R21. Realization dari E1 ke E5
R22. Assignment dari E1 ke E2
R23. Realization dari E14 ke E15
R24. Assignment dari E14 ke E9
R25. Realization dari E16 ke E17
R26. Assignment dari E16 ke E2
R27. Realization dari E19 ke E21
R28. Assignment dari E19 ke E2
R29. Realization dari E4 ke E6
R30. Assignment dari E4 ke E3
R31. Serving dari E3 ke E2
R32. Realization dari E3 ke E6
R33. Serving dari E9 ke E2
R34. Realization dari E9 ke E15
R35. Realization dari E9 ke E11
