Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 6 elemen dan 11 hubungan.
Judul: Beheer Overeenkomstgegevens

Elemen:
E1. Grouping "Ketenproces Beheer Overeenkomstgegevens"
E2. Grouping "Legenda bedrijfsfuncties"
E3. BusinessFunction "Klantbedieningsfunctie" (di dalam E2)
E4. BusinessProcess "BP Bediening Klant" (di dalam E1)
E5. BusinessProcess "BP Verhuren Eenheden" (di dalam E1)
E6. BusinessInteraction "Beheer overeenkomstgegevens"

Hubungan:
R1. Composition dari E1 ke E6
R2. Triggering dari E4 ke E5 "Opvragen Overeenkomst"
R3. Triggering dari E4 ke E5 "Opvragen Huurovereenkomst"
R4. Triggering dari E4 ke E5 "Opvragen Serviceovereenkomst"
R5. Triggering dari E4 ke E5 "Synchroniseren Koopovereenkomst"
R6. Triggering dari E4 ke E5 "Opvragen Onderhoudsovereenkomst"
R7. Triggering dari E5 ke E4 "Synchroniseren Huurovereenkomst"
R8. Triggering dari E5 ke E4 "Synchroniseren Serviceovereenkomst"
R9. Triggering dari E5 ke E4 "Synchroniseren Overeenkomst"
R10. Triggering dari E5 ke E4 "Opvragen Koopovereenkomst"
R11. Triggering dari E5 ke E4 "Synchroniseren Onderhoudsovereenkomst"
