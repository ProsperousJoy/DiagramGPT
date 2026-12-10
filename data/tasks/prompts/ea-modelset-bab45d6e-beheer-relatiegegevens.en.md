Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 12 relationships.
Title: Beheer Relatiegegevens

Elements:
E1. Grouping "Ketenproces Beheer Relatiegegevens"
E2. Grouping "Legenda bedrijfsfuncties"
E3. BusinessFunction "Crediteurenfunctie" (inside E2)
E4. BusinessProcess "BP Bediening Klant" (inside E1)
E5. BusinessProcess "BP Beheren Relatiegegevens" (inside E1)
E6. BusinessFunction "Debiteurenfunctie" (inside E2)
E7. BusinessFunction "Inspectiefunctie" (inside E2)
E8. BusinessFunction "Klantbedieningsfunctie" (inside E2)
E9. BusinessFunction "Onderhoudsfunctie" (inside E2)
E10. BusinessFunction "Onderhoudscontrolefunctie" (inside E2)
E11. BusinessFunction "Technische uitvoer functie" (inside E2)
E12. BusinessFunction "Technische uitvoer controle functie" (inside E2)
E13. BusinessFunction "Vastgoedgegevensbeheerfunctie" (inside E2)
E14. BusinessFunction "Woningwaarderingsfunctie" (inside E2)
E15. BusinessFunction "Relatiebeheerfunctie" (inside E2)
E16. BusinessInteraction "Beheer relatiegegevens"

Relationships:
R1. Triggering from E4 to E5 "Opvragen Signalering"
R2. Triggering from E4 to E5 "Opvragen Betaalgegeven"
R3. Triggering from E4 to E5 "Opvragen Relatie"
R4. Triggering from E4 to E5 "Synchroniseren Contactmoment"
R5. Triggering from E4 to E5 "Doorgeven Relatie"
R6. Triggering from E4 to E5 "Doorgeven Betaalgegeven"
R7. Triggering from E5 to E4 "Synchroniseren Signalering"
R8. Triggering from E5 to E4 "Synchroniseren Betaalgegeven"
R9. Triggering from E5 to E4 "Synchroniseren Relatie"
R10. Triggering from E5 to E4 "Opvragen Contactmoment"
R11. Triggering from E5 to E4 "Doorgeven Contactmomenten"
R12. Composition from E16 to E1
