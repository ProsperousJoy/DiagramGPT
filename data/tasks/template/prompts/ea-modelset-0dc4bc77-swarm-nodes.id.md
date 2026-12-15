Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 4 hubungan.
Judul: swarm-nodes

Elemen:
E1. ApplicationService "proxy"
E2. CommunicationNetwork "proxy SDN"
E3. Node "node-1"
E4. Node "node-2"
E5. Node "node-3"
E6. ApplicationService "go-demo" (di dalam E3)
E7. ApplicationService "go-demo-db" (di dalam E4)
E8. ApplicationService "Swarm manager" (di dalam E3)
E9. ApplicationService "Swarm worker" (di dalam E5)
E10. CommunicationNetwork "go-demo SDN"

Hubungan:
R1. Association dari E6 ke E10
R2. Association dari E6 ke E2
R3. Association dari E7 ke E10
R4. Association dari E1 ke E2
