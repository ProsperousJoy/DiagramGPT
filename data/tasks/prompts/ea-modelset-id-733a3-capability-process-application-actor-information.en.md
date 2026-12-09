Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 11 relationships.
Title: Capability-Process-Application-Actor-Information

Elements:
E1. Label (no label)
E2. Label (no label)
E3. ValueStream "Customer Journey"
E4. Capability "Business Capability 1"
E5. BusinessActor "People"
E6. BusinessProcess "Business Process"
E7. ApplicationComponent "Application Component 1"
E8. ApplicationService "Application Service"
E9. Product "Product"
E10. DataObject "Information Entity"

Relationships:
R1. Serving from E4 to E3
R2. Realization from E6 to E4
R3. Access with accessType=Write from E6 to E10
R4. Assignment from E5 to E6
R5. Realization from E5 to E4
R6. Access with accessType=Write from E5 to E10
R7. Realization from E7 to E6
R8. Access with accessType=Write from E7 to E10
R9. Realization from E7 to E4
R10. Realization from E9 to E4
R11. Aggregation from E9 to E8
