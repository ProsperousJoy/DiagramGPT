Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 8 relationships.
Title: Access Point trust relations

Elements:
E1. DataObject "AP Provider (DC) Certificate"
E2. ApplicationComponent "AS Access Point (DC)"
E3. DataObject "AS4 Message"
E4. ApplicationComponent "AS Access Point (DP)"
E5. DataObject "AP Provider (DP) Certificate"
E6. DataObject "SMP Meta-data"
E7. DataObject "AS4 Receipt"

Relationships:
R1. Access with accessType=Write from E2 to E3
R2. Access with accessType=Read from E2 to E7
R3. Access with accessType=Read from E4 to E3
R4. Access with accessType=Write from E4 to E7
R5. Association from E1 to E3 "used for sealing"
R6. Association from E5 to E7 "used for sealing"
R7. Association from E5 to E3 "encrypted using"
R8. Aggregation from E6 to E5
