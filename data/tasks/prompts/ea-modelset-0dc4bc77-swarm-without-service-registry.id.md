Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 15 hubungan.
Judul: swarm-without-service-registry

Elemen:
E1. Label "User sends a request to one of the managers. For example, run two instances of the go-demo service and one instance of the DB."
E2. BusinessActor "user"
E3. Node "node-1"
E4. Node "node-2"
E5. Node "node-3"
E6. ApplicationService "go-demo" (di dalam E3)
E7. ApplicationService "go-demo-db" (di dalam E5)
E8. ApplicationService "Swarm manager" (di dalam E3)
E9. ApplicationService "Swarm worker" (di dalam E5)
E10. ApplicationService "Docker Engine" (di dalam E3)
E11. Label "Swarm manager compares the current state of the cluster with the desired state, generates tasks, and sends them to Swarm nodes."
E12. Label "Swarm nodes translate received tasks to Docker Engine commands."
E13. Label "Docker Engine manages local containers."

Hubungan:
R1. Triggering dari E8 ke E8
R2. Flow dari E8 ke E10
R3. Triggering dari E8 ke E9
R4. Flow dari E10 ke E6
R5. Flow dari E9 ke E10
R6. Flow dari E10 ke E7
R7. Line dari E1 ke E2
R8. Association dari E2 ke E8
R9. Line dari E11 ke E8
R10. Line dari E12 ke E8
R11. Line dari E12 ke E9
R12. Line dari E12 ke E8
R13. Line dari E13 ke E10
R14. Line dari E13 ke E10
R15. Line dari E13 ke E10
