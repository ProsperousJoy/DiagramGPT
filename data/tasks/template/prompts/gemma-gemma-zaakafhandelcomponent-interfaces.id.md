Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 14 hubungan.
Judul: Zaakafhandelcomponent interfaces

Elemen:
E1. ApplicationComponent "Generiek zaakafhandelcomponent"
E2. ApplicationComponent "Specifiek zaakafhandelcomponent"
E3. Container "Realisatie-relaties voor SWC. Overbodig zodra de GEMMA wiki import deze kan afleiden uit de interface relaties."
E4. ApplicationComponent "Zaakafhandelcomponent"
E5. Constraint "Zaken API-standaard"
E6. Constraint "Catalogi API-standaard"
E7. Constraint "Documenten API-standaard"
E8. ApplicationInterface "Zaken API"
E9. ApplicationInterface "Catalogi API"
E10. ApplicationInterface "Documenten API"
E11. Constraint "Besluiten API-standaard" (di dalam E3)
E12. Constraint "Autorisaties API-standaard" (di dalam E3)
E13. Constraint "Notificaties API-standaard (ontvangen)" (di dalam E3)
E14. ApplicationInterface "Besluiten API"
E15. ApplicationInterface "Autorisaties API"
E16. ApplicationInterface "Notificaties API (ontvangen)"

Hubungan:
R1. Specialization dari E1 ke E4
R2. Realization dari E4 ke E13 "Aanbevolen"
R3. Realization dari E4 ke E5 "Verplicht"
R4. Realization dari E4 ke E11 "Verplicht"
R5. Realization dari E4 ke E12 "Aanbevolen"
R6. Realization dari E4 ke E6 "Verplicht"
R7. Realization dari E4 ke E7 "Verplicht"
R8. Specialization dari E2 ke E4
R9. Serving dari E15 ke E4 "Aanbevolen"
R10. Serving dari E10 ke E4 "Verplicht"
R11. Serving dari E8 ke E4 "Verplicht"
R12. Serving dari E14 ke E4 "Verplicht"
R13. Serving dari E9 ke E4 "Verplicht"
R14. Serving dari E16 ke E4 "Aanbevolen"
