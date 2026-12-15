Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 18 elemen dan 6 hubungan.
Judul: Incasso

Elemen:
E1. Grouping "Ketenproces Incasso"
E2. Grouping "Legenda bedrijfsfuncties"
E3. BusinessFunction "Incassofunctie" (di dalam E2)
E4. BusinessProcess "BP Bediening Klant" (di dalam E1)
E5. BusinessFunction "Debiteurenfunctie" (di dalam E2)
E6. BusinessProcess "Aanvragen betalingsregeling" (di dalam E4)
E7. BusinessFunction "Deurwaarderfunctie" (di dalam E2)
E8. BusinessProcess "BP Incasseren Vorderingen" (di dalam E1)
E9. BusinessProcess "Prenotificatie contractant" (di dalam E8)
E10. BusinessProcess "Incasseren minnelijke vordering" (di dalam E8)
E11. BusinessProcess "Bewaken Incasso" (di dalam E8)
E12. BusinessProcess "Afsluiten betalingsregeling" (di dalam E8)
E13. BusinessProcess "BP Beheren Debiteuren" (di dalam E1)
E14. BusinessProcess "BP Incasseren Vorderingen Deurwaarder" (di dalam E1)
E15. BusinessProcess "In gebreke stellen" (di dalam E14)
E16. BusinessProcess "Invorderen" (di dalam E14)
E17. BusinessProcess "Bewaken betalingsregeling" (di dalam E13)
E18. BusinessInteraction "Incasso"

Hubungan:
R1. Composition dari E18 ke E1
R2. Triggering dari E10 ke E15 "Doorgeven Externe Incasso"
R3. Triggering dari E12 ke E6 "Opvragen betalingsregeling"
R4. Triggering dari E12 ke E17 "Doorgeven betalingsregeling"
R5. Triggering dari E4 ke E14 "Opvragen Externe Incasso"
R6. Triggering dari E6 ke E12 "Aanvragen betalingsregeling"
