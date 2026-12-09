Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 7 relationships.
Title: Klant-tot-klantproces - verbeterd

Elements:
E1. Container "Klant"
E2. BusinessProcess "Voorbereiden" (inside E1)
E3. BusinessProcess "Invullen aanvraag-formulier" (inside E1)
E4. BusinessProcess "Indienen aanvraag" (inside E1)
E5. BusinessProcess "Vervolg" (inside E1)
E6. Container "Gemeente"
E7. BusinessProcess "Intake" (inside E6)
E8. BusinessProcess "Verzamelen stukken" (inside E6)
E9. BusinessProcess "..." (inside E6)
E10. BusinessProcess "Leveren" (inside E6)

Relationships:
R1. Triggering from E2 to E3
R2. Triggering from E3 to E4
R3. Triggering from E4 to E7
R4. Triggering from E7 to E8
R5. Triggering from E9 to E10
R6. Triggering from E10 to E5
R7. Triggering from E8 to E9
