Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 2 relationships.
Title: Beheer Vastgoedgegevens

Elements:
E1. Grouping "Ketenproces Beheer Vastgoedgegevens"
E2. Grouping "Legenda bedrijfsfuncties"
E3. BusinessFunction "Vastgoedgegevensbeheerfunctie" (inside E2)
E4. BusinessProcess "BP Bediening Klant" (inside E1)
E5. BusinessFunction "Woningwaarderingsfunctie" (inside E2)
E6. BusinessFunction "Klantbedieningsfunctie" (inside E2)
E7. BusinessProcess "BP Beheren Vastgoedgegevens" (inside E1)
E8. BusinessProcess "Beheren eenheidgegevens" (inside E7)
E9. BusinessInteraction "Beheer vastgoedgegevens"

Relationships:
R1. Triggering from E4 to E7 "Opvragen WoningwaarderingResultaat"
R2. Composition from E9 to E1
