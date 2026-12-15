Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 7 relationships.
Title: API Gateway Concept

Elements:
E1. Location "Cloud Service Provider"
E2. ApplicationComponent "Application Instance" (inside E1)
E3. SystemSoftware "API Gateway Agent - Cloud Install" (inside E1)
E4. SystemSoftware "Kubernetes" (inside E3)
E5. SystemSoftware "Synchronizer" (inside E4)
E6. SystemSoftware "Message Processor" (inside E4)
E7. ApplicationCollaboration "ESDC instance" (inside E1)
E8. ApplicationComponent "ESDC applications" (inside E7)
E9. SystemSoftware "Universal Data Collection Agent (UDCA)" (inside E4)
E10. BusinessRole "ESDC Users" (inside E1)
E11. ApplicationInterface "API" (inside E8)
E12. BusinessActor "ESDC User"
E13. SystemSoftware "Management API for Runtime Data (MART)" (inside E4)
E14. ApplicationFunction "ESDC Data Layer" (inside E7)
E15. DataObject "Cassandra Datastore" (inside E4)
E16. DataObject "ESDC Data" (inside E14)

Relationships:
R1. Association from E11 to E3
R2. Serving from E10 to E8
R3. Association from E15 to E13
R4. Association from E6 to E15
R5. Serving from E6 to E9
R6. Serving from E6 to E5
R7. Assignment from E12 to E10
