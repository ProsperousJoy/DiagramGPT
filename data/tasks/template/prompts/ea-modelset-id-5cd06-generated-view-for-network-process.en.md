Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 9 relationships.
Title: Generated View for Network Process

Elements:
E1. BusinessActor "Trading Channel"
E2. BusinessService "Data Interchange Service"
E3. BusinessRole "Business User"
E4. BusinessProcess "Network Process Event Stream"
E5. BusinessEvent "Event Application"
E6. BusinessProcess "Message Queue" (inside E4)
E7. BusinessProcess "Routing Process" (inside E4)
E8. BusinessProcess "Transaction Validation" (inside E4)
E9. BusinessProcess "Message Broker Process" (inside E4)
E10. BusinessEvent "Succesful Transaction Event"
E11. BusinessObject "Application Persistance Layer"

Relationships:
R1. Realization from E4 to E2
R2. Triggering from E6 to E7
R3. Access with accessType=Write from E6 to E11
R4. Composition from E7 to E8
R5. Access with accessType=Write from E9 to E11
R6. Triggering from E9 to E10
R7. Triggering from E5 to E6
R8. Assignment from E3 to E4
R9. Serving from E2 to E1
