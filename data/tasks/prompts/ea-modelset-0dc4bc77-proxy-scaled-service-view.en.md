Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 5 relationships.
Title: proxy-scaled-service-view

Elements:
E1. BusinessActor "user"
E2. Node "swarm-cluster"
E3. CommunicationNetwork "routing mesh" (inside E2)
E4. CommunicationNetwork "proxy SDN" (inside E2)
E5. DataObject "Consul" (inside E2)
E6. ApplicationService "proxy" (inside E2)

Relationships:
R1. Access with accessType=ReadWrite from E6 to E5
R2. Association from E3 to E6
R3. Association from E5 to E5
R4. Flow from E6 to E6
R5. Association from E1 to E3
