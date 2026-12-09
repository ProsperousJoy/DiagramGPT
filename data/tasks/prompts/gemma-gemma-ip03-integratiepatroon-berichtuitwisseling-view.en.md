Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 7 relationships.
Title: IP03 Integratiepatroon berichtuitwisseling view

Elements:
E1. ApplicationComponent "Informatiesysteem A"
E2. ApplicationComponent "Informatiesysteem B"
E3. ApplicationComponent "Informatiesysteem C"
E4. ApplicationService "Aanleveren bericht door bron"
E5. ApplicationService "Verzenden bericht naar afnemers"
E6. DataObject "Bericht"
E7. ApplicationComponent "Gemeentelijke servicebuscomponent"

Relationships:
R1. Realization from E7 to E4
R2. Realization from E7 to E5
R3. Serving from E4 to E1
R4. Serving from E5 to E3
R5. Serving from E5 to E2
R6. Association from E5 to E6
R7. Association from E6 to E4
