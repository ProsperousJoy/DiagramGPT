Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 7 relationships.
Title: KV02 Distribueren en synchroniseren van gegevens view

Elements:
E1. ApplicationService "Configureren van bronnen en afnemers"
E2. ApplicationService "Configureren van abonnementen"
E3. ApplicationService "Configureren distributieregels"
E4. ApplicationService "Synchroniseren van gegevens"
E5. ApplicationService "Inwinnen van gegevens"
E6. ApplicationService "Distribueren van gegevens"
E7. ApplicationService "Distribueren en synchroniseren van gegevens"
E8. ApplicationComponent "Gegevensdistributiecomponent"

Relationships:
R1. Aggregation from E7 to E4
R2. Aggregation from E7 to E5
R3. Aggregation from E7 to E6
R4. Aggregation from E7 to E3
R5. Aggregation from E7 to E1
R6. Aggregation from E7 to E2
R7. Realization from E8 to E7
