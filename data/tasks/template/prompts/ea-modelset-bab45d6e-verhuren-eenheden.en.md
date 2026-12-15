Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 17 relationships.
Title: Verhuren Eenheden

Elements:
E1. Grouping "Ketenproces Verhuren Eenheden"
E2. Grouping "Legenda bedrijfsfuncties"
E3. BusinessFunction "Klantbedieningsfunctie" (inside E2)
E4. BusinessProcess "BP Bediening Klant" (inside E1)
E5. BusinessFunction "Vastgoedverhuurfunctie" (inside E2)
E6. BusinessProcess "Intake melding klant" (inside E4)
E7. BusinessFunction "Onderhoudsfunctie" (inside E2)
E8. BusinessFunction "Inspectiefunctie" (inside E2)
E9. BusinessFunction "Vastgoedgegevensbeheerfunctie" (inside E2)
E10. BusinessProcess "BP Verhuren Eenheden" (inside E1)
E11. BusinessProcess "BP Meten Kwaliteit" (inside E1)
E12. BusinessProcess "Verhuren Eenheid" (inside E10)
E13. BusinessProcess "Afhandelen huuropzegging" (inside E10)
E14. BusinessProcess "Voorbereiding nieuwe verhuur" (inside E10)
E15. BusinessProcess "Meten kwaliteit" (inside E10)
E16. BusinessProcess "BP Beheren Overeenkomsten" (inside E1)
E17. BusinessProcess "BP Regisseren Onderhoud" (inside E1)
E18. BusinessProcess "BP Matchen Eenheden" (inside E1)
E19. BusinessProcess "BP Beheren Vastgoedgegevens" (inside E1)
E20. BusinessInteraction "Verhuren Eenheden"

Relationships:
R1. Composition from E1 to E20
R2. Triggering from E4 to E10 "Opvragen huurder cluster"
R3. Triggering from E4 to E10 "Opvragen Verhuurde eenheid"
R4. Triggering from E6 to E13 "Doorgeven Huuropzegging"
R5. Triggering from E19 to E10 "Doorgeven cluster"
R6. Triggering from E19 to E10 "Doorgeven Eenheid"
R7. Triggering from E10 to E4 "Synchroniseren clusters"
R8. Triggering from E10 to E4 "Synchroniseren Verhuurde Eenheid"
R9. Triggering from E10 to E19 "Opvragen Eenheid"
R10. Triggering from E10 to E19 "Opvragen cluster"
R11. Triggering from E14 to E17 "Doorgeven Onderhoudsverzoek"
R12. Triggering from E14 to E18 "Beschikbaar melden eenheid"
R13. Triggering from E13 to E16 "Doorgeven Huurovereenkomst"
R14. Triggering from E15 to E11
R15. Triggering from E12 to E16 "Doorgeven Huurovereenkomst"
R16. Triggering from E17 to E14 "Doorgeven Inspectierapport"
R17. Triggering from E11 to E15
