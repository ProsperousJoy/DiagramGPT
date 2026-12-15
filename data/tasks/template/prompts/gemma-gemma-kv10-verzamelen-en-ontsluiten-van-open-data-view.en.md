Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 5 elements and 4 relationships.
Title: KV10 Verzamelen en ontsluiten van open data view

Elements:
E1. ApplicationService "Inwinnen van open data"
E2. ApplicationService "Delen van open data"
E3. ApplicationService "Transformeren van open data"
E4. ApplicationService "Verzamelen en ontsluiten van open data"
E5. ApplicationComponent "Open-data-portaalcomponent"

Relationships:
R1. Aggregation from E4 to E2
R2. Aggregation from E4 to E1
R3. Aggregation from E4 to E3
R4. Realization from E5 to E4
