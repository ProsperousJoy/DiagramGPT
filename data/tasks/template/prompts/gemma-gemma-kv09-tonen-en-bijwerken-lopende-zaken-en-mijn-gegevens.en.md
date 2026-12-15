Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 7 relationships.
Title: KV09 Tonen en bijwerken lopende zaken en mijn gegevens view

Elements:
E1. ApplicationService "Tonen en bijwerken mijn gegevens (burger)"
E2. ApplicationService "Tonen en bijwerken mijn gegevens (bedrijf)"
E3. ApplicationService "Tonen lopende & afgesloten zaken"
E4. ApplicationService "Tonen berichten"
E5. ApplicationService "Beheren en verwerken van persoonlijke voorkeuren"
E6. ApplicationService "Tonen persoonsgegevens gebruik"
E7. ApplicationService "Tonen en bijwerken lopende zaken en mijn gegevens"
E8. ApplicationComponent "Mijngemeentecomponent"

Relationships:
R1. Aggregation from E7 to E4
R2. Aggregation from E7 to E1
R3. Aggregation from E7 to E6
R4. Aggregation from E7 to E2
R5. Aggregation from E7 to E3
R6. Aggregation from E7 to E5
R7. Realization from E8 to E7
