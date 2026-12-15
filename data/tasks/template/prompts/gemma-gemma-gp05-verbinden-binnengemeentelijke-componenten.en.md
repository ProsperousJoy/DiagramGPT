Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 5 elements and 4 relationships.
Title: GP05 Verbinden binnengemeentelijke componenten

Elements:
E1. ApplicationComponent "Informatiesysteem A"
E2. ApplicationService "Applicatieservice"
E3. ApplicationService "Servicebuscomponentservice"
E4. ApplicationComponent "Informatiesysteem B"
E5. ApplicationComponent "Gemeentelijke servicebuscomponent"

Relationships:
R1. Realization from E5 to E3 "realiseert"
R2. Realization from E1 to E2 "realiseert"
R3. Serving from E3 to E4 "wordt gebruikt door"
R4. Aggregation from E3 to E2 "is onderdeel van"
