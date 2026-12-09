Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 5 elements and 4 relationships.
Title: Generated View for Factory Module

Elements:
E1. ApplicationComponent "Portal Application"
E2. DataObject "Primitive Data Object"
E3. ApplicationComponent "Factory Module"
E4. ApplicationComponent "Egress Component"
E5. ApplicationComponent "Parser Application"

Relationships:
R1. Serving from E4 to E3
R2. Aggregation from E5 to E4
R3. Access with accessType=Write from E1 to E2
R4. Triggering from E1 to E5
