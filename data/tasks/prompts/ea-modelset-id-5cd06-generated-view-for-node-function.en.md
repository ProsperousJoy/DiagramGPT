Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 12 relationships.
Title: Generated View for Node Function

Elements:
E1. Product "Blockchain Service"
E2. ApplicationComponent "Contract Module" (inside E1)
E3. ApplicationInterface "Application Binary Interface"
E4. BusinessFunction "Blockchain Function" (inside E1)
E5. BusinessProcess "Transaction Validation" (inside E1)
E6. BusinessProcess "Network Process Event Stream"
E7. BusinessService "Data Interchange Service"
E8. BusinessFunction "Node Function" (inside E1)
E9. BusinessObject "Business Object"
E10. BusinessEvent "Succesful Transaction Event"
E11. DataObject "Contract Data Object" (inside E1)
E12. BusinessService "Blockchain Business Service"
E13. BusinessObject "Application Persistance Layer"

Relationships:
R1. Access with accessType=Write from E10 to E9
R2. Triggering from E10 to E12
R3. Realization from E1 to E3
R4. Aggregation from E1 to E9
R5. Composition from E8 to E5
R6. Composition from E4 to E5
R7. Association from E11 to E13
R8. Composition from E6 to E5
R9. Realization from E6 to E7
R10. Composition from E12 to E7
R11. Association from E13 to E9
R12. Serving from E3 to E6
