Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 9 relationships.
Title: Relatie bedrijfsobjecten en processen

Elements:
E1. BusinessObject "zaak"
E2. BusinessProcess "Uitvoeren intake"
E3. BusinessProcess "Toetsen indieningsvereisten"
E4. BusinessProcess "Behandelen inhoudelijk"
E5. BusinessProcess "Besluiten aanvraag"
E6. BusinessProcess "Leveren besluit"

Relationships:
R1. Triggering from E4 to E5
R2. Access with accessType=Write from E4 to E1 "bijwerken"
R3. Triggering from E5 to E6
R4. Access with accessType=Write from E5 to E1 "bijwerken"
R5. Access with accessType=Write from E6 to E1 "bijwerken"
R6. Triggering from E3 to E4
R7. Access with accessType=Write from E3 to E1 "bijwerken"
R8. Triggering from E2 to E3
R9. Access with accessType=Write from E2 to E1 "registreren"
