Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 4 elements and 4 relationships.
Title: Publish–subscribe patroon

Elements:
E1. DataObject "Subscription"
E2. ApplicationComponent "Publisher"
E3. ApplicationComponent "Intermediairy"
E4. ApplicationComponent "Subscriber"

Relationships:
R1. Association from E4 to E1
R2. Flow from E2 to E3
R3. Flow from E3 to E4
R4. Access with accessType=Read from E3 to E1
