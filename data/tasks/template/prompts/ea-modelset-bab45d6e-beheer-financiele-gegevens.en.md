Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 5 relationships.
Title: Beheer Financiele gegevens

Elements:
E1. Grouping "Ketenproces Beheer Financiële gegevens"
E2. Grouping "Legenda bedrijfsfuncties"
E3. BusinessFunction "Crediteurenfunctie" (inside E2)
E4. BusinessFunction "Debiteurenfunctie" (inside E2)
E5. BusinessProcess "BP Bediening Klant" (inside E1)
E6. BusinessProcess "BP Beheren Financiële Gegevens" (inside E1)
E7. BusinessInteraction "Beheer financiële gegevens"

Relationships:
R1. Triggering from E5 to E6 "Opvragen Boeking"
R2. Triggering from E5 to E6 "Opvragen Debiteur"
R3. Triggering from E6 to E5 "Synchroniseren Boeking"
R4. Triggering from E6 to E5 "Synchroniseren Debiteur"
R5. Composition from E7 to E1
