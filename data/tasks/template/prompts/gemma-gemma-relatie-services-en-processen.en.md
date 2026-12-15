Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 12 relationships.
Title: Relatie services en processen

Elements:
E1. BusinessRole "Intaker"
E2. BusinessRole "Behandelaar"
E3. BusinessProcess "Uitvoeren intake"
E4. BusinessProcess "Toetsen indieningsvereisten"
E5. BusinessProcess "Behandelen inhoudelijk"
E6. BusinessProcess "Besluiten aanvraag"
E7. BusinessProcess "Leveren besluit"
E8. BusinessRole "Adviseur (ketenpartner)"
E9. BusinessRole "Klant"

Relationships:
R1. Triggering from E5 to E6
R2. Triggering from E6 to E7
R3. Flow from E7 to E9
R4. Triggering from E4 to E5
R5. Triggering from E3 to E4
R6. Assignment from E2 to E5
R7. Assignment from E2 to E7
R8. Assignment from E2 to E4
R9. Assignment from E2 to E6
R10. Assignment from E8 to E5
R11. Assignment from E1 to E3
R12. Assignment from E9 to E3
