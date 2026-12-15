Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 7 hubungan.
Judul: API Gateway Concept

Elemen:
E1. Location "Cloud Service Provider"
E2. ApplicationComponent "Application Instance" (di dalam E1)
E3. SystemSoftware "API Gateway Agent - Cloud Install" (di dalam E1)
E4. SystemSoftware "Kubernetes" (di dalam E3)
E5. SystemSoftware "Synchronizer" (di dalam E4)
E6. SystemSoftware "Message Processor" (di dalam E4)
E7. ApplicationCollaboration "ESDC instance" (di dalam E1)
E8. ApplicationComponent "ESDC applications" (di dalam E7)
E9. SystemSoftware "Universal Data Collection Agent (UDCA)" (di dalam E4)
E10. BusinessRole "ESDC Users" (di dalam E1)
E11. ApplicationInterface "API" (di dalam E8)
E12. BusinessActor "ESDC User"
E13. SystemSoftware "Management API for Runtime Data (MART)" (di dalam E4)
E14. ApplicationFunction "ESDC Data Layer" (di dalam E7)
E15. DataObject "Cassandra Datastore" (di dalam E4)
E16. DataObject "ESDC Data" (di dalam E14)

Hubungan:
R1. Association dari E11 ke E3
R2. Serving dari E10 ke E8
R3. Association dari E15 ke E13
R4. Association dari E6 ke E15
R5. Serving dari E6 ke E9
R6. Serving dari E6 ke E5
R7. Assignment dari E12 ke E10
