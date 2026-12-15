Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 5 elements and 4 relationships.
Title: ba-mgt-broker-overview

Elements:
E1. BusinessProcess "Manage Competent Authority Service Offering"
E2. BusinessProcess "Validate Service Offering" (inside E1)
E3. BusinessProcess "Update Service Offering" (inside E1)
E4. BusinessRole "Evidence Service Broker"
E5. BusinessFunction "Service Offering Management" (inside E4)

Relationships:
R1. Flow from E2 to E3
R2. Assignment from E4 to E1
R3. Serving from E5 to E3
R4. Serving from E5 to E2
