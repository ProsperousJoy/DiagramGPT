Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 13 hubungan.
Judul: SWC beheerview TR

Elemen:
E1. Constraint "STTR - Toepasbare Regels"
E2. Constraint "Toepasbare Regels aanleveren ebMS-standaard"
E3. Constraint "Samengestelde registratie toepasbare regels services API-standaard"
E4. Constraint "Toepasbare Regels verifiëren API-standaard"
E5. Constraint "Omgevingsoverleg configuratie beheren API-standaard"
E6. Constraint "Behandeldienst configuratie beheren API-standaard"
E7. ApplicationInterface "Toepasbare Regels aanleveren ebMS"
E8. ApplicationInterface "Samengestelde Registratie Toepasbare Regels Services API"
E9. ApplicationInterface "Toepasbare Regels verifiëren API"
E10. ApplicationInterface "Omgevingsoverleg configuratie beheren API"
E11. ApplicationInterface "Behandeldienst configuratie beheren API"
E12. ApplicationComponent "Toepasbare regelscomponent"
E13. ApplicationService "Ondersteunen beheer toepasbare regels" (di dalam E12)
E14. ApplicationInterface "Regels bij activiteiten API"
E15. Constraint "Regels bij activiteiten API-standaard"

Hubungan:
R1. Realization dari E8 ke E3
R2. Serving dari E8 ke E12 "Aanbevolen"
R3. Serving dari E7 ke E12 "Verplicht"
R4. Realization dari E7 ke E2
R5. Realization dari E7 ke E1 "Verplicht"
R6. Serving dari E9 ke E12 "Aanbevolen"
R7. Realization dari E9 ke E4
R8. Realization dari E11 ke E6
R9. Serving dari E11 ke E12 "Verplicht"
R10. Realization dari E14 ke E15 "Aanbevolen"
R11. Serving dari E14 ke E12 "Aanbevolen"
R12. Realization dari E10 ke E5
R13. Serving dari E10 ke E12 "Verplicht"
