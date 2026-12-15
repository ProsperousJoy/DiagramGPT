Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 4 relationships.
Title: Generated View for Solidity Kernel

Elements:
E1. ApplicationService "Data Application Service"
E2. ApplicationProcess "Smart Contract Process"
E3. ApplicationService "Network Service Containers" (inside E2)
E4. ApplicationService "Tokenization Service" (inside E2)
E5. ApplicationComponent "Solidity Kernel"
E6. ApplicationComponent "Factory Module" (inside E5)
E7. ApplicationComponent "Contract Module" (inside E5)
E8. DataObject "Primitive Data Object"
E9. ApplicationComponent "Staking Module" (inside E5)
E10. DataObject "Contract Data Object"

Relationships:
R1. Access with accessType=Write from E5 to E8
R2. Assignment from E5 to E2
R3. Access with accessType=Write from E5 to E10
R4. Realization from E2 to E1
