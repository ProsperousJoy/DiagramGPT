Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 7 elemen dan 5 hubungan.
Judul: Beheer Financiele gegevens

Elemen:
E1. Grouping "Ketenproces Beheer Financiële gegevens"
E2. Grouping "Legenda bedrijfsfuncties"
E3. BusinessFunction "Crediteurenfunctie" (di dalam E2)
E4. BusinessFunction "Debiteurenfunctie" (di dalam E2)
E5. BusinessProcess "BP Bediening Klant" (di dalam E1)
E6. BusinessProcess "BP Beheren Financiële Gegevens" (di dalam E1)
E7. BusinessInteraction "Beheer financiële gegevens"

Hubungan:
R1. Triggering dari E5 ke E6 "Opvragen Boeking"
R2. Triggering dari E5 ke E6 "Opvragen Debiteur"
R3. Triggering dari E6 ke E5 "Synchroniseren Boeking"
R4. Triggering dari E6 ke E5 "Synchroniseren Debiteur"
R5. Composition dari E7 ke E1
