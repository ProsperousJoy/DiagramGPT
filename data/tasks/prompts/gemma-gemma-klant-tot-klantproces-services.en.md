Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 15 relationships.
Title: Klant-tot-klantproces - services

Elements:
E1. BusinessService "Bedrijfsservice Vergunningverlening"
E2. BusinessService "Deelservice Intake"
E3. BusinessService "Deelservice Behandeling"
E4. BusinessService "Deelservice levering"
E5. BusinessEvent "Statusmelding" (inside E3)
E6. BusinessProcess "Bedrijfsproces Behandelen vergunningaanvraag"
E7. BusinessProcess "Deelproces Besluiten & leveren" (inside E6)
E8. BusinessProcess "Deelproces Behandelen inhoudelijk" (inside E6)
E9. BusinessProcess "Deelproces Intaken" (inside E6)
E10. BusinessProcess "Bekendmaken besluit vergunningaanvraag" (inside E7)
E11. BusinessProcess "Intake vergunningaanvraag" (inside E9)
E12. BusinessProcess "Toetsen indieningsvereisten vergunningaanvraag" (inside E9)
E13. BusinessProcess "Inhoudelijk behandelen vergunningaanvraag" (inside E8)
E14. BusinessProcess "Besluiten vergunningaanvraag" (inside E7)
E15. BusinessRole "Klant"

Relationships:
R1. Realization from E9 to E2
R2. Triggering from E9 to E5
R3. Triggering from E11 to E12
R4. Triggering from E12 to E13
R5. Realization from E8 to E3
R6. Triggering from E8 to E5
R7. Triggering from E13 to E14
R8. Realization from E7 to E4
R9. Triggering from E7 to E5
R10. Triggering from E14 to E10
R11. Triggering from E10 to E15
R12. Triggering from E15 to E11
R13. Aggregation from E1 to E2
R14. Aggregation from E1 to E3
R15. Aggregation from E1 to E4
