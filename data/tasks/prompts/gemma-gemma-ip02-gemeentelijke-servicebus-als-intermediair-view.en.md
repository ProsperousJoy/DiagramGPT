Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 5 elements and 4 relationships.
Title: IP02 Gemeentelijke servicebus als intermediair view

Elements:
E1. ApplicationService "Applicatieservice"
E2. ApplicationService "Servicebuscomponentservice"
E3. ApplicationComponent "Informatiesysteem B"
E4. ApplicationComponent "Informatiesysteem A"
E5. ApplicationComponent "Gemeentelijke servicebuscomponent"

Relationships:
R1. Realization from E4 to E1 "realiseert"
R2. Serving from E2 to E3 "wordt gebruikt door"
R3. Aggregation from E2 to E1 "is onderdeel van"
R4. Realization from E5 to E2 "realiseert"
