Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 17 hubungan.
Judul: Generated View for Global Chain Stream

Elemen:
E1. Capability "Supply Chain Orchestration"
E2. Capability "Shipper of Choice Capability"
E3. Capability "Digitization"
E4. BusinessService "Blockchain Business Service"
E5. ApplicationComponent "Enterprise Message System"
E6. ApplicationComponent "Parser Application" (di dalam E5)
E7. TechnologyService "Core Service"
E8. TechnologyInterface "API"
E9. ApplicationComponent "Portal Application"
E10. Artifact "Primitive Artifact"
E11. TechnologyInterface "ABI"
E12. Node "Master Node"
E13. SystemSoftware "System Layer"
E14. TechnologyService "Platform Capacity Service"
E15. Node "Kubernetes" (di dalam E13)
E16. CommunicationNetwork "Global Chain Stream"

Hubungan:
R1. Association dari E16 ke E15
R2. Realization dari E15 ke E14
R3. Aggregation dari E12 ke E13
R4. Aggregation dari E12 ke E15
R5. Composition dari E12 ke E8
R6. Assignment dari E12 ke E11
R7. Realization dari E12 ke E7
R8. Serving dari E8 ke E5
R9. Serving dari E14 ke E9
R10. Access dengan accessType=Write dari E11 ke E10
R11. Realization dari E10 ke E5
R12. Composition dari E5 ke E9
R13. Serving dari E5 ke E4
R14. Serving dari E7 ke E5
R15. Realization dari E4 ke E2
R16. Realization dari E4 ke E1
R17. Realization dari E4 ke E3
