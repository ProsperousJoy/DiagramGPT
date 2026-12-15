Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 4 relationships.
Title: Relatie tussen bedrijfsfuncties en deelprocessen

Elements:
E1. BusinessFunction "Klant- en keteninteractie"
E2. BusinessFunction "Ontvangst"
E3. BusinessFunction "Uitvoering"
E4. BusinessProcess "Uitvoeren intake" (inside E1)
E5. BusinessProcess "Toetsen indieningsvereisten" (inside E2)
E6. BusinessProcess "Behandelen inhoudelijk" (inside E3)
E7. BusinessProcess "Leveren besluit" (inside E1)
E8. BusinessProcess "Besluiten aanvraag" (inside E3)

Relationships:
R1. Triggering from E8 to E7
R2. Triggering from E6 to E8
R3. Triggering from E5 to E6
R4. Triggering from E4 to E5
