Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 4 elements and 4 relationships.
Title: Rollen TA-Eventorientatie

Elements:
E1. DataObject "Event"
E2. ApplicationComponent "Producer"
E3. ApplicationComponent "Intermediairy"
E4. ApplicationComponent "Consumer"

Relationships:
R1. Flow from E2 to E3
R2. Flow from E3 to E4
R3. Association from R2 to E1
R4. Association from E1 to R1
