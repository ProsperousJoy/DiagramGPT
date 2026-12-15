Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 7 hubungan.
Judul: swarm-standalone

Elemen:
E1. Label "A user sends a request with the desired state to one of the Swarm managers."
E2. DataObject "service registry"
E3. BusinessActor "user"
E4. Node "node-1"
E5. Node "node-2"
E6. Node "node-3"
E7. ApplicationService "go-demo" (di dalam E4)
E8. ApplicationService "go-demo-db" (di dalam E6)
E9. ApplicationService "Swarm manager" (di dalam E4)
E10. ApplicationService "Swarm worker" (di dalam E6)
E11. ApplicationService "Docker Engine" (di dalam E4)
E12. Label "Swarm manager gets the cluster information from the service registry, creates a set of tasks, and dispaches them to Swarm workers (managers in this context act as workers as well)."
E13. Label "Swarm workers translate the tasks into commands and send them to the local Docker Engine which, in turn, runs or stops containers."
E14. Label "Swarm workers continuously monitor Docker events and update the service registry."

Hubungan:
R1. Access dengan accessType=Read dari E9 ke E2
R2. Line dari E9 ke E12
R3. Line dari E9 ke E13
R4. Line dari E10 ke E14
R5. Access dengan accessType=Write dari E10 ke E2
R6. Association dari E3 ke E9
R7. Line dari E1 ke E3
