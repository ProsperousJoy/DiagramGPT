Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 5 elements and 4 relationships.
Title: KV05 Registreren en delen van gegevenssets view

Elements:
E1. ApplicationService "Inzamelen en transformeren van gegevens"
E2. ApplicationService "Opslaan van gegevenssets"
E3. ApplicationService "Delen van gegevenssets"
E4. ApplicationService "Registreren en delen van gegevenssets"
E5. ApplicationComponent "Data-warehousecomponent"

Relationships:
R1. Aggregation from E4 to E1
R2. Aggregation from E4 to E2
R3. Aggregation from E4 to E3
R4. Realization from E5 to E4
