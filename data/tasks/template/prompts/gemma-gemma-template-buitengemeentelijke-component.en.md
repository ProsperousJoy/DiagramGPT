Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 4 elements and 3 relationships.
Title: Template buitengemeentelijke component

Elements:
E1. Grouping "Basisregistraties"
E2. ApplicationInterface "BAG bevragen API"
E3. Constraint "BAG bevragen API-standaard"
E4. ApplicationComponent "LV-BAG - Basisregistratie Adressen en Gebouwen"

Relationships:
R1. Composition from E4 to E2
R2. Realization from E2 to E3
R3. Aggregation from E1 to E4
