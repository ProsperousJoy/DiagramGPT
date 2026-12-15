Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 18 elements and 6 relationships.
Title: Incasso

Elements:
E1. Grouping "Ketenproces Incasso"
E2. Grouping "Legenda bedrijfsfuncties"
E3. BusinessFunction "Incassofunctie" (inside E2)
E4. BusinessProcess "BP Bediening Klant" (inside E1)
E5. BusinessFunction "Debiteurenfunctie" (inside E2)
E6. BusinessProcess "Aanvragen betalingsregeling" (inside E4)
E7. BusinessFunction "Deurwaarderfunctie" (inside E2)
E8. BusinessProcess "BP Incasseren Vorderingen" (inside E1)
E9. BusinessProcess "Prenotificatie contractant" (inside E8)
E10. BusinessProcess "Incasseren minnelijke vordering" (inside E8)
E11. BusinessProcess "Bewaken Incasso" (inside E8)
E12. BusinessProcess "Afsluiten betalingsregeling" (inside E8)
E13. BusinessProcess "BP Beheren Debiteuren" (inside E1)
E14. BusinessProcess "BP Incasseren Vorderingen Deurwaarder" (inside E1)
E15. BusinessProcess "In gebreke stellen" (inside E14)
E16. BusinessProcess "Invorderen" (inside E14)
E17. BusinessProcess "Bewaken betalingsregeling" (inside E13)
E18. BusinessInteraction "Incasso"

Relationships:
R1. Composition from E18 to E1
R2. Triggering from E10 to E15 "Doorgeven Externe Incasso"
R3. Triggering from E12 to E6 "Opvragen betalingsregeling"
R4. Triggering from E12 to E17 "Doorgeven betalingsregeling"
R5. Triggering from E4 to E14 "Opvragen Externe Incasso"
R6. Triggering from E6 to E12 "Aanvragen betalingsregeling"
