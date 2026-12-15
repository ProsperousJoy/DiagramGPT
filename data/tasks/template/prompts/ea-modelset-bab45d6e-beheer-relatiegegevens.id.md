Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 12 hubungan.
Judul: Beheer Relatiegegevens

Elemen:
E1. Grouping "Ketenproces Beheer Relatiegegevens"
E2. Grouping "Legenda bedrijfsfuncties"
E3. BusinessFunction "Crediteurenfunctie" (di dalam E2)
E4. BusinessProcess "BP Bediening Klant" (di dalam E1)
E5. BusinessProcess "BP Beheren Relatiegegevens" (di dalam E1)
E6. BusinessFunction "Debiteurenfunctie" (di dalam E2)
E7. BusinessFunction "Inspectiefunctie" (di dalam E2)
E8. BusinessFunction "Klantbedieningsfunctie" (di dalam E2)
E9. BusinessFunction "Onderhoudsfunctie" (di dalam E2)
E10. BusinessFunction "Onderhoudscontrolefunctie" (di dalam E2)
E11. BusinessFunction "Technische uitvoer functie" (di dalam E2)
E12. BusinessFunction "Technische uitvoer controle functie" (di dalam E2)
E13. BusinessFunction "Vastgoedgegevensbeheerfunctie" (di dalam E2)
E14. BusinessFunction "Woningwaarderingsfunctie" (di dalam E2)
E15. BusinessFunction "Relatiebeheerfunctie" (di dalam E2)
E16. BusinessInteraction "Beheer relatiegegevens"

Hubungan:
R1. Triggering dari E4 ke E5 "Opvragen Signalering"
R2. Triggering dari E4 ke E5 "Opvragen Betaalgegeven"
R3. Triggering dari E4 ke E5 "Opvragen Relatie"
R4. Triggering dari E4 ke E5 "Synchroniseren Contactmoment"
R5. Triggering dari E4 ke E5 "Doorgeven Relatie"
R6. Triggering dari E4 ke E5 "Doorgeven Betaalgegeven"
R7. Triggering dari E5 ke E4 "Synchroniseren Signalering"
R8. Triggering dari E5 ke E4 "Synchroniseren Betaalgegeven"
R9. Triggering dari E5 ke E4 "Synchroniseren Relatie"
R10. Triggering dari E5 ke E4 "Opvragen Contactmoment"
R11. Triggering dari E5 ke E4 "Doorgeven Contactmomenten"
R12. Composition dari E16 ke E1
