Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 15 hubungan.
Judul: Generated View for Application Logic

Elemen:
E1. BusinessService "Blockchain Business Service"
E2. BusinessProcess "Supply Chain Business Process"
E3. BusinessActor "Trading Channel"
E4. BusinessEvent "Succesful Transaction Event"
E5. BusinessProcess "Routing Process"
E6. ApplicationService "Network Service Containers"
E7. ApplicationComponent "Container Application"
E8. ApplicationComponent "Enterprise Message System"
E9. ApplicationComponent "Portal Application" (di dalam E7)
E10. ApplicationComponent "Parser Application" (di dalam E8)
E11. ApplicationComponent "Egress Component" (di dalam E8)
E12. ApplicationCollaboration "Network Synchronization"
E13. ApplicationInteraction "Application Logic" (di dalam E9)
E14. ApplicationComponent "Rules Component" (di dalam E8)
E15. ApplicationComponent "Ingress Component" (di dalam E8)
E16. DataObject "Container Image"

Hubungan:
R1. Serving dari E2 ke E5
R2. Assignment dari E3 ke E2
R3. Composition dari E8 ke E9
R4. Serving dari E8 ke E1
R5. Triggering dari E8 ke E6
R6. Aggregation dari E10 ke E14
R7. Aggregation dari E10 ke E15
R8. Aggregation dari E10 ke E11
R9. Serving dari E11 ke E4
R10. Triggering dari E4 ke E1
R11. Association dari E4 ke E6
R12. Access dengan accessType=Write dari E7 ke E16
R13. Triggering dari E1 ke E5
R14. Triggering dari E5 ke E7
R15. Assignment dari E12 ke E6
