Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 14 relationships.
Title: Generated View for Contract Artifact

Elements:
E1. BusinessProcess "Transaction Validation"
E2. ApplicationComponent "Factory Module"
E3. BusinessProcess "Routing Process"
E4. BusinessService "Blockchain Business Service"
E5. BusinessEvent "Succesful Transaction Event"
E6. BusinessService "Data Interchange Service"
E7. DataObject "Contract Data Object"
E8. ApplicationService "Tokenization Service"
E9. ApplicationService "Data Application Service"
E10. DataObject "Primitive Data Object"
E11. Artifact "Contract Artifact"
E12. Contract "Contract" (inside E11)
E13. Artifact "Primitive Artifact"
E14. Contract "Primitive" (inside E13)

Relationships:
R1. Realization from E13 to E10
R2. Access with accessType=Write from E9 to E10
R3. Realization from E9 to E6
R4. Access with accessType=Write from E9 to E7
R5. Composition from E4 to E6
R6. Access with accessType=Write from E4 to E7
R7. Triggering from E4 to E3
R8. Triggering from E4 to E1
R9. Access with accessType=Write from E2 to E7
R10. Realization from E2 to E5
R11. Composition from E3 to E1
R12. Triggering from E1 to E2
R13. Triggering from E5 to E8
R14. Access with accessType=Write from E8 to E11
