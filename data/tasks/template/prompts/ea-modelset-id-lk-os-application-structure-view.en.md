Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 3 relationships.
Title: Application Structure View

Elements:
E1. ApplicationComponent "Home & Away Policy Administration"
E2. ApplicationComponent "Customer Data Access" (inside E1)
E3. DataObject "Customer File Data"
E4. ApplicationComponent "Risk Assessment" (inside E1)
E5. ApplicationComponent "Claim Data Management" (inside E1)
E6. DataObject "Damage Claim Data"
E7. ApplicationComponent "Policy Data Management" (inside E1)
E8. DataObject "Insurance Policy Data"

Relationships:
R1. Access with accessType=Write from E5 to E6
R2. Access with accessType=Write from E7 to E8
R3. Access with accessType=Write from E2 to E3
