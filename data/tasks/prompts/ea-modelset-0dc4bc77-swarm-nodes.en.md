Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 4 relationships.
Title: swarm-nodes

Elements:
E1. ApplicationService "proxy"
E2. CommunicationNetwork "proxy SDN"
E3. Node "node-1"
E4. Node "node-2"
E5. Node "node-3"
E6. ApplicationService "go-demo" (inside E3)
E7. ApplicationService "go-demo-db" (inside E4)
E8. ApplicationService "Swarm manager" (inside E3)
E9. ApplicationService "Swarm worker" (inside E5)
E10. CommunicationNetwork "go-demo SDN"

Relationships:
R1. Association from E6 to E10
R2. Association from E6 to E2
R3. Association from E7 to E10
R4. Association from E1 to E2
