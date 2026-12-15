Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 5 relationships.
Title: KV01 Aanleveren van informatie view

Elements:
E1. ApplicationService "Authenticeren ketenpartner"
E2. ApplicationService "Aanleveren van zaakinformatie"
E3. ApplicationService "Aanleveren van verantwoordingsinformatie"
E4. ApplicationService "Aanleveren van statistische informatie"
E5. ApplicationService "Aanleveren van informatie"
E6. ApplicationComponent "Ketenpartner-portaalcomponent"

Relationships:
R1. Aggregation from E5 to E4
R2. Aggregation from E5 to E3
R3. Aggregation from E5 to E1
R4. Aggregation from E5 to E2
R5. Realization from E6 to E5
