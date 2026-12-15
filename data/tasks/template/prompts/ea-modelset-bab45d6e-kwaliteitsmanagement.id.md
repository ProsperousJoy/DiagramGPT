Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 6 hubungan.
Judul: Kwaliteitsmanagement

Elemen:
E1. Grouping "Ketenproces Kwaliteitsmanagement"
E2. Grouping "Legenda bedrijfsfuncties"
E3. BusinessProcess "Bedrijfsproces corporatie" (di dalam E1)
E4. BusinessFunction "Kwaliteitsmanagementfunctie" (di dalam E2)
E5. BusinessFunction "Onderzoeksfunctie" (di dalam E2)
E6. BusinessFunction "Kennismanagementfunctie" (di dalam E2)
E7. BusinessProcess "BP Meten Kwaliteit" (di dalam E1)
E8. BusinessProcess "Intake verzoek kwaliteitsmeting" (di dalam E7)
E9. BusinessProcess "Leveren kwaliteitsmeting" (di dalam E7)
E10. BusinessProcess "Monitoren kwaliteit" (di dalam E7)
E11. BusinessProcess "BP Uitvoeren Onderzoek" (di dalam E1)
E12. BusinessProcess "Intake onderzoeksopdracht" (di dalam E11)
E13. BusinessProcess "Uitnodigen onderzoek" (di dalam E11)
E14. BusinessProcess "Uitvoeren onderzoek" (di dalam E11)
E15. BusinessProcess "Leveren onderzoeksresultaat" (di dalam E11)
E16. BusinessInteraction "Kwaliteitsmanagement"

Hubungan:
R1. Triggering dari E9 ke E3 "Doorgeven kwaliteitmetingsresultaat"
R2. Triggering dari E8 ke E12 "Doorgeven onderzoeksopdracht"
R3. Triggering dari E15 ke E9 "Doorgeven onderzoeksresultaat"
R4. Triggering dari E3 ke E8 "Doorgeven kwaliteitmetingsverzoek"
R5. Triggering dari E3 ke E12 "Doorgeven onderzoeksopdracht"
R6. Composition dari E16 ke E1
