Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 15 hubungan.
Judul: LV12 KNOOP- Gegevensknooppunt voor (Basis)registraties

Elemen:
E1. BusinessService "Faciliteren gebruik (Basis) registraties via berichtenverkeer en webservices"
E2. Grouping "Sectorale interconnectiviteit"
E3. ApplicationService "Bevragen basisregistratiegegevens" (di dalam E2)
E4. ApplicationComponent "KNOOP- Gegevensknooppunt voor (Basis)registraties" (di dalam E2)
E5. Constraint "StUF BG"
E6. ApplicationService "Melden basisregistratie gebeurtenissen" (di dalam E2)
E7. ApplicationService "Ontvangen WOZ gegevens" (di dalam E2)
E8. ApplicationComponent "WOZ-taxatiecomponent"
E9. Constraint "StUF tax"
E10. ApplicationComponent "WOZ-beheercomponent"
E11. ApplicationComponent "Gegevensmagazijncomponent"
E12. Constraint "StUF HR"
E13. ApplicationComponent "Bedrijven- en instellingen-registratiecomponent"

Hubungan:
R1. Realization dari E4 ke E7
R2. Realization dari E4 ke E3
R3. Realization dari E4 ke E6
R4. Serving dari E4 ke E1
R5. Realization dari E7 ke E9
R6. Realization dari E3 ke E5
R7. Realization dari E6 ke E5
R8. Realization dari E10 ke E5 "Aanbevolen"
R9. Realization dari E10 ke E9 "Aanbevolen"
R10. Realization dari E11 ke E5 "Verplicht"
R11. Realization dari E11 ke E12 "Aanbevolen"
R12. Realization dari E13 ke E5 "Verplicht"
R13. Realization dari E13 ke E12 "Aanbevolen"
R14. Realization dari E8 ke E5 "Aanbevolen"
R15. Realization dari E8 ke E9 "Aanbevolen"
