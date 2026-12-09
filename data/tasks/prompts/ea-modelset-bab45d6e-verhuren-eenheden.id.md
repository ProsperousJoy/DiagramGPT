Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 17 hubungan.
Judul: Verhuren Eenheden

Elemen:
E1. Grouping "Ketenproces Verhuren Eenheden"
E2. Grouping "Legenda bedrijfsfuncties"
E3. BusinessFunction "Klantbedieningsfunctie" (di dalam E2)
E4. BusinessProcess "BP Bediening Klant" (di dalam E1)
E5. BusinessFunction "Vastgoedverhuurfunctie" (di dalam E2)
E6. BusinessProcess "Intake melding klant" (di dalam E4)
E7. BusinessFunction "Onderhoudsfunctie" (di dalam E2)
E8. BusinessFunction "Inspectiefunctie" (di dalam E2)
E9. BusinessFunction "Vastgoedgegevensbeheerfunctie" (di dalam E2)
E10. BusinessProcess "BP Verhuren Eenheden" (di dalam E1)
E11. BusinessProcess "BP Meten Kwaliteit" (di dalam E1)
E12. BusinessProcess "Verhuren Eenheid" (di dalam E10)
E13. BusinessProcess "Afhandelen huuropzegging" (di dalam E10)
E14. BusinessProcess "Voorbereiding nieuwe verhuur" (di dalam E10)
E15. BusinessProcess "Meten kwaliteit" (di dalam E10)
E16. BusinessProcess "BP Beheren Overeenkomsten" (di dalam E1)
E17. BusinessProcess "BP Regisseren Onderhoud" (di dalam E1)
E18. BusinessProcess "BP Matchen Eenheden" (di dalam E1)
E19. BusinessProcess "BP Beheren Vastgoedgegevens" (di dalam E1)
E20. BusinessInteraction "Verhuren Eenheden"

Hubungan:
R1. Composition dari E1 ke E20
R2. Triggering dari E4 ke E10 "Opvragen huurder cluster"
R3. Triggering dari E4 ke E10 "Opvragen Verhuurde eenheid"
R4. Triggering dari E6 ke E13 "Doorgeven Huuropzegging"
R5. Triggering dari E19 ke E10 "Doorgeven cluster"
R6. Triggering dari E19 ke E10 "Doorgeven Eenheid"
R7. Triggering dari E10 ke E4 "Synchroniseren clusters"
R8. Triggering dari E10 ke E4 "Synchroniseren Verhuurde Eenheid"
R9. Triggering dari E10 ke E19 "Opvragen Eenheid"
R10. Triggering dari E10 ke E19 "Opvragen cluster"
R11. Triggering dari E14 ke E17 "Doorgeven Onderhoudsverzoek"
R12. Triggering dari E14 ke E18 "Beschikbaar melden eenheid"
R13. Triggering dari E13 ke E16 "Doorgeven Huurovereenkomst"
R14. Triggering dari E15 ke E11
R15. Triggering dari E12 ke E16 "Doorgeven Huurovereenkomst"
R16. Triggering dari E17 ke E14 "Doorgeven Inspectierapport"
R17. Triggering dari E11 ke E15
