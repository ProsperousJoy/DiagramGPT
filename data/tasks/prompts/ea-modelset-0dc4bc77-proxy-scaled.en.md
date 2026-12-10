Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 4 relationships.
Title: proxy-scaled

Elements:
E1. BusinessActor "user"
E2. Path "DNS"
E3. Node "swarm-cluster"
E4. CommunicationNetwork "routing mesh" (inside E3)
E5. CommunicationNetwork "go-demo SDN" (inside E3)
E6. CommunicationNetwork "proxy SDN" (inside E3)
E7. ApplicationService "proxy" (inside E3)
E8. ApplicationService "go-demo-db" (inside E3)
E9. ApplicationService "go-demo" (inside E3)

Relationships:
R1. Association from E7 to E6
R2. Association from E4 to E7
R3. Association from E1 to E2
R4. Association from E2 to E4
