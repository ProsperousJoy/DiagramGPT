Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 7 relationships.
Title: swarm-standalone

Elements:
E1. Label "A user sends a request with the desired state to one of the Swarm managers."
E2. DataObject "service registry"
E3. BusinessActor "user"
E4. Node "node-1"
E5. Node "node-2"
E6. Node "node-3"
E7. ApplicationService "go-demo" (inside E4)
E8. ApplicationService "go-demo-db" (inside E6)
E9. ApplicationService "Swarm manager" (inside E4)
E10. ApplicationService "Swarm worker" (inside E6)
E11. ApplicationService "Docker Engine" (inside E4)
E12. Label "Swarm manager gets the cluster information from the service registry, creates a set of tasks, and dispaches them to Swarm workers (managers in this context act as workers as well)."
E13. Label "Swarm workers translate the tasks into commands and send them to the local Docker Engine which, in turn, runs or stops containers."
E14. Label "Swarm workers continuously monitor Docker events and update the service registry."

Relationships:
R1. Access with accessType=Read from E9 to E2
R2. Line from E9 to E12
R3. Line from E9 to E13
R4. Line from E10 to E14
R5. Access with accessType=Write from E10 to E2
R6. Association from E3 to E9
R7. Line from E1 to E3
