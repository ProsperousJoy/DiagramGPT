Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 5 relationships.
Title: KV03 Inwinnen en routeren van notificaties view

Elements:
E1. ApplicationService "Routeren van notificaties"
E2. ApplicationService "Configureren van bronnen en afnemers"
E3. ApplicationService "Configureren van abonnementen"
E4. ApplicationService "Ontvangen van notificaties"
E5. ApplicationService "Inwinnen en routeren van notificaties"
E6. ApplicationComponent "Notificatierouteringcomponent"

Relationships:
R1. Aggregation from E5 to E2
R2. Aggregation from E5 to E3
R3. Aggregation from E5 to E4
R4. Aggregation from E5 to E1
R5. Realization from E6 to E5
