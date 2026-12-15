Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 6 relationships.
Title: Kwaliteitsmanagement

Elements:
E1. Grouping "Ketenproces Kwaliteitsmanagement"
E2. Grouping "Legenda bedrijfsfuncties"
E3. BusinessProcess "Bedrijfsproces corporatie" (inside E1)
E4. BusinessFunction "Kwaliteitsmanagementfunctie" (inside E2)
E5. BusinessFunction "Onderzoeksfunctie" (inside E2)
E6. BusinessFunction "Kennismanagementfunctie" (inside E2)
E7. BusinessProcess "BP Meten Kwaliteit" (inside E1)
E8. BusinessProcess "Intake verzoek kwaliteitsmeting" (inside E7)
E9. BusinessProcess "Leveren kwaliteitsmeting" (inside E7)
E10. BusinessProcess "Monitoren kwaliteit" (inside E7)
E11. BusinessProcess "BP Uitvoeren Onderzoek" (inside E1)
E12. BusinessProcess "Intake onderzoeksopdracht" (inside E11)
E13. BusinessProcess "Uitnodigen onderzoek" (inside E11)
E14. BusinessProcess "Uitvoeren onderzoek" (inside E11)
E15. BusinessProcess "Leveren onderzoeksresultaat" (inside E11)
E16. BusinessInteraction "Kwaliteitsmanagement"

Relationships:
R1. Triggering from E9 to E3 "Doorgeven kwaliteitmetingsresultaat"
R2. Triggering from E8 to E12 "Doorgeven onderzoeksopdracht"
R3. Triggering from E15 to E9 "Doorgeven onderzoeksresultaat"
R4. Triggering from E3 to E8 "Doorgeven kwaliteitmetingsverzoek"
R5. Triggering from E3 to E12 "Doorgeven onderzoeksopdracht"
R6. Composition from E16 to E1
