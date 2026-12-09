Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 15 relationships.
Title: swarm-without-service-registry

Elements:
E1. Label "User sends a request to one of the managers. For example, run two instances of the go-demo service and one instance of the DB."
E2. BusinessActor "user"
E3. Node "node-1"
E4. Node "node-2"
E5. Node "node-3"
E6. ApplicationService "go-demo" (inside E3)
E7. ApplicationService "go-demo-db" (inside E5)
E8. ApplicationService "Swarm manager" (inside E3)
E9. ApplicationService "Swarm worker" (inside E5)
E10. ApplicationService "Docker Engine" (inside E3)
E11. Label "Swarm manager compares the current state of the cluster with the desired state, generates tasks, and sends them to Swarm nodes."
E12. Label "Swarm nodes translate received tasks to Docker Engine commands."
E13. Label "Docker Engine manages local containers."

Relationships:
R1. Triggering from E8 to E8
R2. Flow from E8 to E10
R3. Triggering from E8 to E9
R4. Flow from E10 to E6
R5. Flow from E9 to E10
R6. Flow from E10 to E7
R7. Line from E1 to E2
R8. Association from E2 to E8
R9. Line from E11 to E8
R10. Line from E12 to E8
R11. Line from E12 to E9
R12. Line from E12 to E8
R13. Line from E13 to E10
R14. Line from E13 to E10
R15. Line from E13 to E10
