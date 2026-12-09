Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 2 hubungan.
Judul: Beheer Vastgoedgegevens

Elemen:
E1. Grouping "Ketenproces Beheer Vastgoedgegevens"
E2. Grouping "Legenda bedrijfsfuncties"
E3. BusinessFunction "Vastgoedgegevensbeheerfunctie" (di dalam E2)
E4. BusinessProcess "BP Bediening Klant" (di dalam E1)
E5. BusinessFunction "Woningwaarderingsfunctie" (di dalam E2)
E6. BusinessFunction "Klantbedieningsfunctie" (di dalam E2)
E7. BusinessProcess "BP Beheren Vastgoedgegevens" (di dalam E1)
E8. BusinessProcess "Beheren eenheidgegevens" (di dalam E7)
E9. BusinessInteraction "Beheer vastgoedgegevens"

Hubungan:
R1. Triggering dari E4 ke E7 "Opvragen WoningwaarderingResultaat"
R2. Composition dari E9 ke E1
