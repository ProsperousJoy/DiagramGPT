Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 30 elemen dan 22 hubungan.
Judul: Highlevel viewpoint

Elemen:
E1. Container "Legal view"
E2. Grouping "Legal Functional Content" (di dalam E1)
E3. BusinessObject "Legal Act" (di dalam E2)
E4. BusinessObject "Shared Legal Framework" (di dalam E1)
E5. CourseOfAction "Public Policy" (di dalam E2)
E6. Container "Organisational view"
E7. Grouping "Organisational Functional Content" (di dalam E6)
E8. BusinessCollaboration "Digital Public Service Delivery Model" (di dalam E7)
E9. BusinessObject "Shared Governance Framework" (di dalam E6)
E10. BusinessInterface "Digital Public Service Delivery" (di dalam E7)
E11. Capability "Digital Business Capability" (di dalam E7)
E12. BusinessObject "Information" (di dalam E7)
E13. BusinessService "Digital Public Service" (di dalam E7)
E14. Container "Technical view - application"
E15. Container "Semantic view"
E16. Grouping "Semantic Functional Component content" (di dalam E15)
E17. Grouping "Technical Application Functional content" (di dalam E14)
E18. Representation "Representation" (di dalam E16)
E19. DataObject "Ontology" (di dalam E16)
E20. ApplicationComponent "Interoperable Digital Solution" (di dalam E17)
E21. DataObject "Data" (di dalam E18)
E22. Grouping "Application Presentation and Access Enablers" (di dalam E20)
E23. ApplicationInterface "Human Interface" (di dalam E22)
E24. ApplicationInterface "Machine to Machine Interface" (di dalam E22)
E25. ApplicationService "Digital Solution Service" (di dalam E20)
E26. DataObject "Shared Knowledge Base" (di dalam E15)
E27. ApplicationComponent "Shared Platform" (di dalam E17)
E28. ApplicationComponent "Digital Solution Component" (di dalam E20)
E29. Container "Technical view - infrastructure"
E30. TechnologyService "Computing Hosting, Networking, and Data Hosting Infrastructure" (di dalam E29)

Hubungan:
R1. Composition dari E20 ke E27
R2. Aggregation dari E20 ke E20
R3. Assignment dari E23 ke E25
R4. Assignment dari E24 ke E25
R5. Access dengan accessType=Write dari E25 ke E26
R6. Realization dari E28 ke E25
R7. Aggregation dari E26 ke E16
R8. Association dari E16 ke E12
R9. Serving dari E30 ke E28
R10. Aggregation dari E9 ke E7
R11. Serving dari E10 ke E8
R12. Assignment dari E10 ke E13
R13. Realization dari E13 ke E11
R14. Access dengan accessType=Write dari E13 ke E12
R15. Aggregation dari E13 ke E13
R16. Realization dari E13 ke E5
R17. Aggregation dari E12 ke E12
R18. Realization dari E3 ke E5
R19. Aggregation dari E4 ke E2
R20. Influence dari E4 ke E7
R21. Influence dari E4 ke E16
R22. Influence dari E4 ke E17
