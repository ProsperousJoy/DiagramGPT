Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 5 elements and 5 relationships.
Title: 005 Basic Application Pattern

Elements:
E1. ApplicationService "(Application Service)"
E2. ApplicationInterface "(Application Interface)"
E3. DataObject "(Data Object)"
E4. ApplicationFunction "(Application Function)"
E5. ApplicationComponent "(Application Component)"

Relationships:
R1. Assignment from E5 to E4 "perform"
R2. Composition from E5 to E2 "Compose"
R3. Access with accessType=Write from E4 to E3 "Access"
R4. Realization from E4 to E1 "Realize"
R5. Assignment from E2 to E1 "perform"
