Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 7 elemen dan 9 hubungan.
Judul: Casemanagement

Elemen:
E1. Grouping "Ketenproces Beheren Dossiers"
E2. Grouping "Legenda bedrijfsfuncties"
E3. BusinessFunction "Klantbedieningsfunctie" (di dalam E2)
E4. BusinessProcess "BP Bediening Klant" (di dalam E1)
E5. BusinessProcess "BP Beheren Dossier" (di dalam E1)
E6. BusinessProcess "BP Beheren Caseload" (di dalam E1)
E7. BusinessInteraction "Beheren Dossiers"

Hubungan:
R1. Triggering dari E4 ke E6 "Opvragen Zaak"
R2. Triggering dari E4 ke E5 "Opvragen Dossier"
R3. Triggering dari E4 ke E5 "Opvragen Informatieobject"
R4. Triggering dari E4 ke E6 "Doorgeven Zaak"
R5. Triggering dari E4 ke E5 "Doorgeven Informatieobject"
R6. Triggering dari E6 ke E4 "Synchroniseren Zaak"
R7. Triggering dari E5 ke E4 "Synchroniseren Dossier"
R8. Triggering dari E5 ke E4 "Synchroniseren Informatieobject"
R9. Composition dari E7 ke E1
