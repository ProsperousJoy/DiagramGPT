Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 4 hubungan.
Judul: proxy-scaled

Elemen:
E1. BusinessActor "user"
E2. Path "DNS"
E3. Node "swarm-cluster"
E4. CommunicationNetwork "routing mesh" (di dalam E3)
E5. CommunicationNetwork "go-demo SDN" (di dalam E3)
E6. CommunicationNetwork "proxy SDN" (di dalam E3)
E7. ApplicationService "proxy" (di dalam E3)
E8. ApplicationService "go-demo-db" (di dalam E3)
E9. ApplicationService "go-demo" (di dalam E3)

Hubungan:
R1. Association dari E7 ke E6
R2. Association dari E4 ke E7
R3. Association dari E1 ke E2
R4. Association dari E2 ke E4
