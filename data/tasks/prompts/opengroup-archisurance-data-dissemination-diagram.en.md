Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 9 relationships.
Title: Data Dissemination Diagram

Elements:
E1. BusinessObject "Customer Record"
E2. BusinessObject "Insurance File"
E3. BusinessObject "Claim"
E4. BusinessObject "Insurance Policy"
E5. ApplicationComponent "Home & Away Policy Administration"
E6. DataObject "Claim Data"
E7. ApplicationFunction "Customer Data Access" (inside E5)
E8. ApplicationFunction "Policy Data Management" (inside E5)
E9. DataObject "Customer Data"
E10. DataObject "Policy Data"

Relationships:
R1. Realization from E10 to E4
R2. Realization from E6 to E3
R3. Composition from E2 to E3
R4. Composition from E2 to E4
R5. Aggregation from E1 to E2
R6. Access with accessType=Write from E7 to E9
R7. Access with accessType=Write from E8 to E6
R8. Access with accessType=Write from E8 to E10
R9. Realization from E9 to E1
