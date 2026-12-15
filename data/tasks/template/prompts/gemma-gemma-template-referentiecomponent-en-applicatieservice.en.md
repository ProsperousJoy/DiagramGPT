Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 5 elements and 4 relationships.
Title: Template referentiecomponent en applicatieservice

Elements:
E1. Grouping "Ondersteunings applicatieservices voor gemeente"
E2. BusinessFunction "Gebouwen- en ruimtenbeveiliging"
E3. ApplicationComponent "Aanwezigheid- en toegangscontrolecomponent"
E4. ApplicationService "Ondersteunen van gebouw-, ruimte- en locatietoegang."
E5. BusinessFunction "Huisvesting"

Relationships:
R1. Realization from E3 to E4
R2. Serving from E4 to E5
R3. Serving from E4 to E2
R4. Aggregation from E1 to E4
