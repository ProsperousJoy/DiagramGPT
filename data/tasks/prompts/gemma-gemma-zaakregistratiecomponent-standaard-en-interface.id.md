Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 13 hubungan.
Judul: Zaakregistratiecomponent standaard en interface

Elemen:
E1. Container "GEMMA 2 - verplichte en aanbevolen standaarden"
E2. ApplicationComponent "E-formulieren publicatie-en-beheercomponent" (di dalam E1)
E3. ApplicationComponent "Mijngemeentecomponent" (di dalam E1)
E4. ApplicationComponent "Zaakafhandelcomponent" (di dalam E1)
E5. ApplicationComponent "Relatiebeheercomponent (CRM)" (di dalam E1)
E6. ApplicationService "Zaakgericht werken"
E7. Constraint "Zaken API-standaard" (di dalam E1)
E8. ApplicationInterface "Zaken API"
E9. ApplicationComponent "Zaakregistratiecomponent" (di dalam E1)

Hubungan:
R1. Realization dari E9 ke E7 "Verplicht"
R2. Composition dari E9 ke E8 "Verplicht"
R3. Realization dari E5 ke E7 "Verplicht"
R4. Realization dari E3 ke E7 "Verplicht"
R5. Realization dari E2 ke E7 "Verplicht"
R6. Realization dari E4 ke E7 "Verplicht"
R7. Realization dari E6 ke E7
R8. Realization dari E8 ke E7
R9. Serving dari E8 ke E2 "Verplicht"
R10. Serving dari E8 ke E3 "Verplicht"
R11. Serving dari E8 ke E4 "Verplicht"
R12. Serving dari E8 ke E5 "Verplicht"
R13. Assignment dari E8 ke E6
