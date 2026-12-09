Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 7 relationships.
Title: Application Behaviour View

Elements:
E1. ApplicationService "Policy Creation Service"
E2. ApplicationComponent "Home & Away Policy Administration"
E3. ApplicationFunction "Policy Creation" (inside E2)
E4. ApplicationFunction "Calculate Risk" (inside E3)
E5. ApplicationFunction "Calculate Premium" (inside E3)
E6. ApplicationFunction "Create Policy" (inside E3)
E7. ApplicationFunction "Store Policy" (inside E3)
E8. DataObject "Insurance Request Data"
E9. DataObject "Insurance Policy Data"
E10. DataObject "Customer File Data"

Relationships:
R1. Realization from E2 to E1
R2. Access with accessType=Read from E4 to E8
R3. Triggering from E4 to E5
R4. Access with accessType=Write from E6 to E9
R5. Triggering from E6 to E7
R6. Triggering from E5 to E6
R7. Access with accessType=Write from E7 to E10
