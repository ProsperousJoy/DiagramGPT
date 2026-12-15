Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 8 hubungan.
Judul: Conceptual Model for Integrated Public Service Provisioning viewpoint

Elemen:
E1. Grouping "Integrated Public Service Governance"
E2. Grouping "Organisational Functional Content" (di dalam E1)
E3. Principle "Security and privacy" (di dalam E1)
E4. BusinessInterface "Digital Public Service Delivery" (di dalam E2)
E5. Capability "Digital Business Capability" (di dalam E2)
E6. BusinessService "Digital Public Service" (di dalam E2)
E7. Assessment "Key Interoperability Enablers" (di dalam E1)
E8. Grouping "Coordination for Integrated Service Delivery" (di dalam E1)
E9. ApplicationService "Orchestration Service" (di dalam E8)
E10. Grouping "External Information Sources and Services" (di dalam E1)
E11. Grouping "Internal Information Sources and Services" (di dalam E1)
E12. Grouping "Information sources" (di dalam E11)
E13. Grouping "Services" (di dalam E10)
E14. DataObject "Data" (di dalam E12)
E15. ApplicationService "Digital Solution Service" (di dalam E13)

Hubungan:
R1. Realization dari E6 ke E5
R2. Flow dari E6 ke E8
R3. Aggregation dari E6 ke E6
R4. Assignment dari E4 ke E6
R5. Association dari E8 ke E10
R6. Association dari E8 ke E11
R7. Association dari E7 ke E8
R8. Association dari E7 ke E2
