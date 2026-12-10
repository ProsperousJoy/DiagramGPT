Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 15 hubungan.
Judul: Klant-tot-klantproces - services

Elemen:
E1. BusinessService "Bedrijfsservice Vergunningverlening"
E2. BusinessService "Deelservice Intake"
E3. BusinessService "Deelservice Behandeling"
E4. BusinessService "Deelservice levering"
E5. BusinessEvent "Statusmelding" (di dalam E3)
E6. BusinessProcess "Bedrijfsproces Behandelen vergunningaanvraag"
E7. BusinessProcess "Deelproces Besluiten & leveren" (di dalam E6)
E8. BusinessProcess "Deelproces Behandelen inhoudelijk" (di dalam E6)
E9. BusinessProcess "Deelproces Intaken" (di dalam E6)
E10. BusinessProcess "Bekendmaken besluit vergunningaanvraag" (di dalam E7)
E11. BusinessProcess "Intake vergunningaanvraag" (di dalam E9)
E12. BusinessProcess "Toetsen indieningsvereisten vergunningaanvraag" (di dalam E9)
E13. BusinessProcess "Inhoudelijk behandelen vergunningaanvraag" (di dalam E8)
E14. BusinessProcess "Besluiten vergunningaanvraag" (di dalam E7)
E15. BusinessRole "Klant"

Hubungan:
R1. Realization dari E9 ke E2
R2. Triggering dari E9 ke E5
R3. Triggering dari E11 ke E12
R4. Triggering dari E12 ke E13
R5. Realization dari E8 ke E3
R6. Triggering dari E8 ke E5
R7. Triggering dari E13 ke E14
R8. Realization dari E7 ke E4
R9. Triggering dari E7 ke E5
R10. Triggering dari E14 ke E10
R11. Triggering dari E10 ke E15
R12. Triggering dari E15 ke E11
R13. Aggregation dari E1 ke E2
R14. Aggregation dari E1 ke E3
R15. Aggregation dari E1 ke E4
