Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 11 relationships.
Title: Beheer Overeenkomstgegevens

Elements:
E1. Grouping "Ketenproces Beheer Overeenkomstgegevens"
E2. Grouping "Legenda bedrijfsfuncties"
E3. BusinessFunction "Klantbedieningsfunctie" (inside E2)
E4. BusinessProcess "BP Bediening Klant" (inside E1)
E5. BusinessProcess "BP Verhuren Eenheden" (inside E1)
E6. BusinessInteraction "Beheer overeenkomstgegevens"

Relationships:
R1. Composition from E1 to E6
R2. Triggering from E4 to E5 "Opvragen Overeenkomst"
R3. Triggering from E4 to E5 "Opvragen Huurovereenkomst"
R4. Triggering from E4 to E5 "Opvragen Serviceovereenkomst"
R5. Triggering from E4 to E5 "Synchroniseren Koopovereenkomst"
R6. Triggering from E4 to E5 "Opvragen Onderhoudsovereenkomst"
R7. Triggering from E5 to E4 "Synchroniseren Huurovereenkomst"
R8. Triggering from E5 to E4 "Synchroniseren Serviceovereenkomst"
R9. Triggering from E5 to E4 "Synchroniseren Overeenkomst"
R10. Triggering from E5 to E4 "Opvragen Koopovereenkomst"
R11. Triggering from E5 to E4 "Synchroniseren Onderhoudsovereenkomst"
