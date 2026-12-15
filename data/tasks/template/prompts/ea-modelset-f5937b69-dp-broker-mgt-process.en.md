Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 8 relationships.
Title: dp-broker-mgt-process

Elements:
E1. BusinessProcess "Manage Evidence Provisioning Service"
E2. BusinessRole "Data Provider"
E3. BusinessActor "Competent Authority"
E4. BusinessProcess "Identify Evidence Provisioning Capability" (inside E1)
E5. BusinessProcess "Publish Service Offering" (inside E1)
E6. BusinessObject "Service Offering"
E7. BusinessProcess "Manage Competent Authority Service Offering"
E8. BusinessRole "Evidence Service Broker"
E9. BusinessActor "Network Management Agency"
E10. BusinessProcess "Validate Service Offering" (inside E7)
E11. BusinessProcess "Update Service Offering" (inside E7)

Relationships:
R1. Flow from E4 to E5
R2. Access with accessType=Write from E5 to E6
R3. Assignment from E2 to E1
R4. Assignment from E8 to E7
R5. Access with accessType=Read from E7 to E6
R6. Flow from E10 to E11
R7. Assignment from E3 to E2
R8. Assignment from E9 to E8
