Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 3 elements and 3 relationships.
Title: MVC

Elements:
E1. ApplicationInterface "Näkymä (View)"
E2. ApplicationFunction "Käsittelijä (Controller)"
E3. DataObject "Malli (Model)"

Relationships:
R1. Serving from E1 to E2
R2. Access with accessType=Write from E1 to E3
R3. Access with accessType=Write from E2 to E3
