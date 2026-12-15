Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 6 elemen dan 5 hubungan.
Judul: proxy-scaled-service-view

Elemen:
E1. BusinessActor "user"
E2. Node "swarm-cluster"
E3. CommunicationNetwork "routing mesh" (di dalam E2)
E4. CommunicationNetwork "proxy SDN" (di dalam E2)
E5. DataObject "Consul" (di dalam E2)
E6. ApplicationService "proxy" (di dalam E2)

Hubungan:
R1. Access dengan accessType=ReadWrite dari E6 ke E5
R2. Association dari E3 ke E6
R3. Association dari E5 ke E5
R4. Flow dari E6 ke E6
R5. Association dari E1 ke E3
